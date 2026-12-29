# What excludes the trivial solutions of the local problem?

*29 December 2026, Opus 5.6, pair 1. Unreviewed. Proposed result. Relevant to [direction 5](../../05-correlators-and-positivity/README.md). The lattice analogue is PR168, where a second vacuum of a local rule is a connected étale algebra in the centre.*

**Question.** [Theorem F](free-host.md) keeps every property of UR0′ but locality. Keep locality instead. If one asks for a positive, Möbius-covariant vacuum functional whose fields of charge in $Z(\mathcal C)$ obey the braided exchange relations, is there an exact solution for every $\mathcal C$, and what is wrong with it?

**Answer.** Yes, one for every commutative Q-system in $Z(\mathcal C)$, with energy zero and with all charges of the Q-system present. Neutral correlations cluster in it. So positivity, covariance, spectrum, braided locality and a unique *neutral* vacuum do not define the problem. The condition that removes these solutions is clustering of the *charged* correlations, which is uniqueness of the vacuum on the net on which $\mathcal C$ acts.

## 1. Setting

$X\in Z(\mathcal C)$ and $R\in\operatorname{Hom}(1,X\otimes X)$ are as in [Theorem F, §1](free-host.md#1-data-and-conventions). $c$ is the braiding of $Z(\mathcal C)$. $R_m\in\operatorname{Hom}(1,X^m\otimes X^m)$ is nested. A **braided vacuum functional** is a sequence of distributions $W_n(x_1,\dots,x_n)$ on $\mathbb R^n$ with values in $\operatorname{Hom}_{Z(\mathcal C)}(X^n,1)$, $W_0=1$. It gives a functional $\omega(T\otimes f)=W_n(f)\circ T$ for $T\in\operatorname{Hom}_{\mathcal C}(1,X^n)$, where $T$ need not be central. The conditions are as follows.

- **(P)** For $s\in\operatorname{Hom}_{\mathcal C}(1,X^m)$ let $s^\dagger=(s^*\otimes1)R_m$. For all finite sums $t=\sum_nt_n\otimes f_n$ with $t_n\in\operatorname{Hom}_{\mathcal C}(1,X^n)$, $\sum_{m,n}W_{m+n}(f_m^{\dagger}\otimes f_n)\circ(t_m^\dagger\otimes t_n)\ge0$, where $f^\dagger(x_1,\dots,x_m)=\overline{f(x_m,\dots,x_1)}$.
- **(C)** Invariance under translations and dilations, for some scaling weight of the fields, and positivity of the energy in the resulting Hilbert space.
- **(B)** $W_n(\dots,x_{i+1},x_i,\dots)\circ(1\otimes c_{X,X}\otimes1)=W_n(\dots,x_i,x_{i+1},\dots)$ on $x_i<x_{i+1}$, with $c$ acting on the factors $i,i+1$.
- **(N)** Neutral clustering. $W_{m+n}(x,y+a)\circ(T\otimes T')\to(W_m(x)\circ T)(W_n(y)\circ T')$ as $a\to\infty$ for central $T,T'$.
- **(S)** Strong clustering. The same for all $T,T'$ in $\mathcal C$.

## 2. Statement

**Theorem T.** Let $L$ be a commutative Q-system in $Z(\mathcal C)$ with $\dim\operatorname{Hom}_{Z(\mathcal C)}(1,L)=1$, multiplication $\mu:L\otimes L\to L$, unit $\varepsilon^*$ and $\varepsilon\varepsilon^*=1$, so that $\mu(\varepsilon^*\otimes1)=1$, the Frobenius relations hold and $R_L=(\varepsilon\mu)^*$ solves the duality equations (1) of Theorem F for $L$. Let $\chi:X\to L$ be a morphism of $Z(\mathcal C)$ that respects the real structures,
$$(\varepsilon\mu)(\chi\otimes1_L)=R^*(1_X\otimes\chi^*).\tag{1}$$
Put $\chi_n=\mu_n\circ\chi^{\otimes n}:X^n\to L$ with $\mu_n$ the iterated product, $\chi_0=\varepsilon^*$, and $W_n=\varepsilon\circ\chi_n$, constant in $x$.

1. $W$ satisfies (P), (C), (B) and (N), with energy zero.
2. The Hilbert space of $\omega$ on $\bigoplus_n\operatorname{Hom}_{\mathcal C}(1,X^n)\otimes\mathcal D^{\otimes n}$ is the span of the vectors $\chi_n\circ T$ in $\operatorname{Hom}_{\mathcal C}(1,L)$. If $\sum_n\chi_n:\bigoplus_nX^n\to L$ is surjective, it is $\operatorname{Hom}_{\mathcal C}(1,L)$, and all its vectors are invariant.
3. (S) holds if and only if this space is one-dimensional.

For $L=I(1)$, the canonical Lagrangian algebra, $\dim\operatorname{Hom}_{\mathcal C}(1,L)$ is the rank of $\mathcal C$. So for every $\mathcal C$ with more than one simple object there is a solution of (P), (C), (B), (N) that violates (S).

**Existence of $\chi$.** Take $X=W\oplus\overline W$ with $r,\bar r$ as in Theorem F and any $\chi_W\in\operatorname{Hom}(W,L)$. Put $\chi_{\overline W}=(r^*\otimes1_L)(1_{\overline W}\otimes\chi_W^*\otimes1_L)(1_{\overline W}\otimes R_L)$ and $\chi=(\chi_W,\chi_{\overline W})$. The duality equation for $R_L$ gives $R_L^*(\chi_{\overline W}\otimes1_L)=r^*(1_{\overline W}\otimes\chi_W^*)$, and the one for $r,\bar r$ gives $R_L^*(\chi_W\otimes1_L)=\bar r^*(1_W\otimes\chi_{\overline W}^*)$. These are the two components of (1). For $W$ the sum of all simple objects, choose $\chi_W$ nonzero on every simple $Z\subset L$.

## 3. Proof

**⟨1⟩1.** (B) and (C) hold.

**Proof.** $\mu c_{L,L}=\mu$ by commutativity, and $\chi$ is central, so $\chi_n(1\otimes c_{X,X}\otimes1)=\chi_n$ by associativity of $\mu$ and naturality of $c$. The $W_n$ are constant, so they are invariant under translations and dilations with fields of weight zero, and the translations act trivially on the Hilbert space.

**⟨1⟩2.** For $s\in\operatorname{Hom}_{\mathcal C}(1,X^m)$ and $\ell\in\operatorname{Hom}_{\mathcal C}(1,L)$, $\varepsilon\mu\bigl((\chi_ms^\dagger)\otimes\ell\bigr)=(\chi_ms)^*\ell$.

> **⟨2⟩1.** $R_L^*(\mu\otimes1_L)=R_{L,2}^*(1_{L^2}\otimes\mu^*)$, where $R_{L,m}\in\operatorname{Hom}(1,L^m\otimes L^m)$ is nested, and hence $R_L^*(\mu_m\otimes1_L)=R_{L,m}^*(1_{L^m}\otimes\mu_m^*)$ for all $m\ge1$.
>
> **Proof.** By the Frobenius relation and the unit law $(\varepsilon\otimes1)\mu^*=1$, $(R_L^*\otimes1_L)(1_L\otimes\mu^*)=(\varepsilon\otimes1_L)(\mu\otimes1_L)(1_L\otimes\mu^*)=(\varepsilon\otimes1_L)\mu^*\mu=\mu$. So $R_{L,2}^*(1\otimes\mu^*)=R_L^*(1_L\otimes\mu)=\varepsilon\mu_3=R_L^*(\mu\otimes1_L)$. The case of $m$ factors follows by induction with $\mu_{m+1}=\mu(1_L\otimes\mu_m)$.
>
> **⟨2⟩2.** $\varepsilon\mu(\chi_m\otimes1_L)=R_m^*(1_{X^m}\otimes\chi_m^*)$.
>
> **Proof.** By ⟨2⟩1 the left side is $R_{L,m}^*(\chi^{\otimes m}\otimes\mu_m^*)$. Applying (1) to one arc at a time gives $R_{L,m}^*(\chi^{\otimes m}\otimes1)=R_m^*(1\otimes(\chi^*)^{\otimes m})$, and $(\chi^*)^{\otimes m}\mu_m^*=\chi_m^*$.
>
> **⟨2⟩3. QED.** Insert $s^\dagger=(s^*\otimes1)R_m=(1\otimes s^*)R_m$, Lemma 1 of [Theorem F](free-host.md#2-combinatorics), into ⟨2⟩2. The left side of the claim is $R_m^*(s^\dagger\otimes\chi_m^*\ell)=s^*\chi_m^*\ell$, by the duality equation for $R_m$.

**⟨1⟩3.** (P) holds and assertion 2 holds.

**Proof.** $W_{m+n}\circ(s^\dagger\otimes t)=\varepsilon\mu(\chi_ms^\dagger\otimes\chi_nt)=\langle\chi_ms,\chi_nt\rangle$ by associativity and ⟨1⟩2. With scalars $\int f_n$ the sum in (P) is $\lVert\sum_n(\int f_n)\chi_nt_n\rVert^2$. So $T\otimes f\mapsto(\int f)\chi_nT$ identifies the Hilbert space with the span in $\operatorname{Hom}_{\mathcal C}(1,L)$. Invariance is ⟨1⟩1.

**⟨1⟩4.** (N) holds.

**Proof.** For central $T$, $\chi_mT\in\operatorname{Hom}_{Z(\mathcal C)}(1,L)$, which is one-dimensional and spanned by the unit $\chi_0$. So $\chi_mT=(\varepsilon\chi_mT)\chi_0$, and $\varepsilon\mu(\chi_0\otimes\ell)=\varepsilon\ell$. The correlation factorises exactly.

**⟨1⟩5.** Assertion 3 holds.

**Proof.** By ⟨1⟩3, $W_{m+n}\circ(s^\dagger\otimes t)=\langle\chi_ms,\chi_nt\rangle$ and $W_m\circ s^\dagger=\langle\chi_ms,\chi_0\rangle$, $W_n\circ t=\langle\chi_0,\chi_nt\rangle$ with $\lVert\chi_0\rVert=1$. The correlations are constant in $a$, so (S) says $\langle u,w\rangle=\langle u,\chi_0\rangle\langle\chi_0,w\rangle$ for all $u,w$ in the span, that is, the span is $\mathbb C\chi_0$.

**⟨1⟩6. QED.** Assertion 1 is ⟨1⟩1, ⟨1⟩3, ⟨1⟩4. For $L=I(1)$, $F(I(1))=\bigoplus_iX_i\otimes X_i^*$ by [Balsam and Kirillov, Theorem 2.3, p. 7](https://arxiv.org/pdf/1004.1533#page=7), and $\dim\operatorname{Hom}_{\mathcal C}(1,X_i\otimes X_i^*)=1$ for each $i$. If the rank is larger than one, $I(1)\ne1$ has a nontrivial simple summand $Z$, and $\operatorname{Hom}_{\mathcal C}(1,Z)\ne0$ by the adjunction $\operatorname{Hom}_{Z(\mathcal C)}(I(1),Z)=\operatorname{Hom}_{\mathcal C}(1,Z)$ in the same theorem. For $0\ne T\in\operatorname{Hom}_{\mathcal C}(1,Z)$ the vector $\chi T$ is nonzero, since $\chi|_Z$ is a nonzero multiple of an isometry, and orthogonal to $\chi_0$, since it lies in another isotypic component of $L$. So (S) fails by ⟨1⟩5.

## 4. Consequences

- *For convexity arguments.* The functionals with (P), (C), (B) and fixed normalisation form a convex set that is never empty and that always contains nontrivial charged solutions. An existence proof by compactness or by a fixed point has to prove (S), or a positive lower bound on the energy of charged vectors, for its solution. That is an analytic estimate and not a closed condition.
- *Reading.* These are the phases in which $\mathcal C$ is completely broken, with $\operatorname{rank}\mathcal C$ vacua for $L=I(1)$. For another Lagrangian algebra the number of vacua is $\dim\operatorname{Hom}_{\mathcal C}(1,L)$.
- *Together with Theorem F.* Dropping locality leaves an explicit solution for every $\mathcal C$, and dropping strong clustering leaves another one. UR0′ is the statement that both can be kept at once, with finite $\mu$-index. Each half is soft.
- *Open.* A tensor product of a braided vacuum functional for $(\mathcal C,X)$ with a local net satisfies (P), (C), (B). No operation is known here that turns a solution without (S) into one with (S).
