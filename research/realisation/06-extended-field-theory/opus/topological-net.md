# A topological continuum net for every fusion category

**Question.** For an arbitrary unitary fusion category $\mathcal C$, how much of UR0 can be had at once, in the continuum, with no lattice and no limit?

**Answer.** The topological part. An explicit functor on intervals satisfies locality, split, inner covariance and the vacuum axiom of Bartels, Douglas and Henriques. Its solitons are $\mathcal C\otimes\mathsf{Hilb}$ and its sectors on the circle are $Z(\mathcal C)\otimes\mathsf{Hilb}$. It fails strong additivity, irreducibility (its interval algebras are not factors) and positive energy. It is not a conformal net and does not prove UR0. No claim of novelty is made.

**Review status.** The Fable prover of pair 6 [reviewed](../fable/review-topological-net.md) an earlier text. Accepted there: items 1, 2 and 5, and the equivalence of categories in item 3, with item 1 restricted in axiom (v) to the initial boundary point. Not reviewed by them: the fusion in item 3 and item 4. Added since and unreviewed: the final boundary point in ⟨1⟩1⟨2⟩4, the reason for continuity in (F2), the last sentence of item 1, and item 6. Their objections to the statement and to §5 are adopted below.

## 1. Inputs and conventions

- **(N)** Net axioms: Bartels, Douglas, Henriques, [arXiv:1302.2604v3](https://arxiv.org/pdf/1302.2604v3), Definition 1.1, p. 4. A net is a functor from intervals and embeddings to von Neumann algebras, continuous, with (i) locality, (ii) strong additivity, (iii) split, (iv) inner covariance, (v) vacuum sector. By their Remark 1.5, p. 5, continuity may be tested on $\operatorname{Diff}^+(I)\to\operatorname{Aut}\mathcal A(I)$. They state on p. 4 that positive energy is not required.
- **(C)** $\mathcal C$ is a unitary fusion category with simple unit $1$, simple objects $\operatorname{Irr}$, and the canonical conjugation $x\mapsto\bar x$ with balanced, spherical evaluations and coevaluations, as recalled in Henriques and Penneys, [arXiv:1511.05226v2](https://arxiv.org/pdf/1511.05226v2), §2.2, p. 5. Associators are suppressed. $R_x:1\to\bar x\otimes x$ is the coevaluation, $R_x^*R_x=d_x$.
- **(CH)** $\mathcal C_{\mathsf H}=\mathcal C\otimes_{\mathsf{Vec}}\mathsf{Hilb}$ has objects $\bigoplus_{x\in\operatorname{Irr}}x\otimes V_x$ with $V_x$ separable Hilbert spaces, and $\operatorname{Hom}=\bigoplus_xB(V_x,W_x)$. For $x\in\operatorname{Irr}$, $\operatorname{Hom}(x,F)$ is a Hilbert space with $\langle f,g\rangle1_x=f^*g$. A half-braiding on $W\in\mathcal C_{\mathsf H}$ is a unitary natural family $e_x:W\otimes x\to x\otimes W$ with $e_1=1$ and $e_{x\otimes y}=(1_x\otimes e_y)(e_x\otimes1_y)$. It extends uniquely by direct sums to all $V\in\mathcal C_{\mathsf H}$ in place of $x$. The pairs $(W,e)$ form $Z(\mathcal C)_{\mathsf H}$, which is $Z(\mathcal C)\otimes\mathsf{Hilb}$ because a separable $W$ with half-braiding is a representation of the finite-dimensional C*-algebra (tube algebra) of $\mathcal C$.
- **(Rot)** For $U,Y\in\mathcal C_{\mathsf H}$ the *rotation* $r_{U}:\operatorname{Hom}(1,U\otimes Y)\to\operatorname{Hom}(1,Y\otimes U)$ is $r_u(\xi)=(R_u^*\otimes1_{Y\otimes u})(1_{\bar u}\otimes\xi\otimes1_u)R_u$ for simple $u$, extended by direct sums. It is natural in $U$ and $Y$, and $r_{U_1\otimes U_2}=r_{U_2}r_{U_1}$, by the pivotal calculus of (C). It is unitary: with $\hat\xi=(R_u^*\otimes1_Y)(1_{\bar u}\otimes\xi):\bar u\to Y$ and $\hat\xi^*\hat\xi=c$, one has $\xi=(1_u\otimes\hat\xi)\bar R_u$ and $r_u\xi=(\hat\xi\otimes1_u)R_u$, so both have norm squared $c\,d_u$. It is onto since the inverse is given by the mirrored formula.

**The net.** Put $X=Y\oplus\bar Y$ with $Y=\bigoplus_{x\in\operatorname{Irr}}x$. It carries a canonical real structure $X\cong\bar X$ that exchanges the summands. For an oriented interval $I$ let $\Delta_n(I)$ be the space of ordered $n$-tuples $t_1<\dots<t_n$ in $I$, let $L^2(\Delta_n(I))$ be its space of square-integrable half-densities, and
$$F(I)=\bigoplus_{n\ge0}L^2(\Delta_n(I))\otimes X^{\otimes n}\in\mathcal C_{\mathsf H},\qquad \mathcal A_{\mathcal C}(I)=\operatorname{End}_{\mathcal C_{\mathsf H}}(F(I)).$$
The term $n=0$ is $1$. It gives an isometry $\epsilon_I:1\to F(I)$, the empty configuration. Every simple object occurs in $F(I)$ with infinite multiplicity.

- **(F1)** If $I=I_1\cup I_2$ with $I_1$ before $I_2$ and one common endpoint, then $F(I)=F(I_1)\otimes F(I_2)$ unitarily, associatively, and $\epsilon_I=\epsilon_{I_1}\otimes\epsilon_{I_2}$. Up to a null set $\Delta_n(I)=\bigsqcup_k\Delta_k(I_1)\times\Delta_{n-k}(I_2)$.
- **(F2)** An orientation-preserving diffeomorphism $\varphi:I\to I'$ gives a unitary $u_\varphi:F(I)\to F(I')$ by transport of half-densities, functorial, compatible with (F1), and strongly continuous on each $\operatorname{Hom}(x,F(I))$ for the $C^\infty$ topology. Indeed $(u_\varphi\xi)(t)=\xi(\varphi^{-1}(t))\prod_j\varphi^{-1\prime}(t_j)^{1/2}$. For continuous $\xi$ with compact support in the interior of $\Delta_n(I)$ this converges uniformly as $\varphi$ converges in $C^1$, such $\xi$ are dense, and the $u_\varphi$ are isometries. The same holds for embeddings.
- **(F3)** Reversing the orientation gives $\overline{F(I)}\cong F(\bar I)$ by complex conjugation, order reversal and $X\cong\bar X$, compatibly with (F1) and (F2).

An orientation-preserving embedding $\iota:J\to I$ with $I=L\cup\iota J\cup R$ acts by $\mathcal A_{\mathcal C}(\iota)(a)=1_{F(L)}\otimes u_\iota au_\iota^*\otimes1_{F(R)}$. The orientation-reversing identity $I\to\bar I$ acts by the antihomomorphism $a\mapsto\overline{a^*}$ through (F3).

## 2. Statement

**Theorem T.** Let $\mathcal C$ be any unitary fusion category.

1. $\mathcal A_{\mathcal C}$ is a continuous functor as in (N) and satisfies (i), (iii), (iv) and (v). In (iii) the intervals may touch, and in (iv) every orientation-preserving diffeomorphism of $I$ is inner. Each $\mathcal A_{\mathcal C}(I)$ is a direct sum of $|\operatorname{Irr}\mathcal C|$ factors of type I. So the net is irreducible, meaning that interval algebras are factors, only for $\mathcal C\simeq\mathsf{Vec}$, and its interval algebras are never of type III.
2. $\mathcal A_{\mathcal C}(I\cup J)=\mathcal A_{\mathcal C}(I)\vee\mathcal A_{\mathcal C}(J)$ if $I,J$ overlap in an interval and $I\cup J$ is an interval. Strong additivity (ii) fails exactly when $\mathcal C\not\simeq\mathsf{Vec}$.
3. Solitons, meaning compatible normal unital representations of the $\mathcal A_{\mathcal C}(I)$ for $I\subset S^1$ whose interior omits a base point $q$, form a category equivalent to $\mathcal C\otimes\mathsf{Hilb}$, and Connes fusion corresponds to $\otimes$.
4. Sectors on $S^1$ form a category equivalent to $Z(\mathcal C)\otimes\mathsf{Hilb}$, and restriction to solitons is the forgetful functor.
5. The vacuum sector carries a unitary representation of $\operatorname{Diff}^+(S^1)$ with an invariant vector, and the generator of rotations is unbounded above and below.
6. In no irreducible sector is there a unitary one-parameter group that implements the rotations of the net and has a generator bounded below. So positive energy cannot be reached within the locally normal representations of $\mathcal A_{\mathcal C}$.

## 3. Three lemmas

**Lemma R.** *Input.* $F\in\mathcal C_{\mathsf H}$ containing every simple object. *Output.* $W\mapsto\operatorname{Hom}(1,W\otimes F)$, with $a\in\operatorname{End}(F)$ acting by $1_W\otimes a$, is an equivalence from $\mathcal C_{\mathsf H}$ to separable normal unital representations of $\operatorname{End}(F)$. In particular a bounded map $\operatorname{Hom}(1,W\otimes F)\to\operatorname{Hom}(1,W'\otimes F)$ that commutes with $\operatorname{End}(F)$ is $g\otimes1_F$ for a unique $g:W\to W'$.

**⟨1⟩1.** $\operatorname{End}(F)=\bigoplus_xB(H_x)$ with $H_x=\operatorname{Hom}(x,F)\ne0$, a finite sum. Its separable normal unital representations are $\bigoplus_xK_x\otimes H_x$, with morphisms $\bigoplus_xB(K_x,K'_x)$.

**Proof.** Definition of (CH) and the representation theory of type I factors.

**⟨1⟩2.** $\operatorname{Hom}(1,W\otimes F)=\bigoplus_x\operatorname{Hom}(1,W\otimes x)\otimes H_x$, and $W\mapsto(\operatorname{Hom}(1,W\otimes x))_x$ is an equivalence from $\mathcal C_{\mathsf H}$ to $\operatorname{Irr}$-tuples of separable Hilbert spaces.

**Proof.** Decompose $F$. Only the $\bar x$ part of $W$ contributes to $\operatorname{Hom}(1,W\otimes x)$, with one-dimensional $\operatorname{Hom}(1,\bar x\otimes x)$.

**⟨1⟩QED.** Combine ⟨1⟩1 and ⟨1⟩2.

**Lemma A.** *Input.* $A=F(L)$, $B=F(M)$, $C=F(R)$ for consecutive intervals $L,M,R$. *Output.* $\operatorname{End}(A\otimes B)\otimes1_C$ and $1_A\otimes\operatorname{End}(B\otimes C)$ generate $\operatorname{End}(A\otimes B\otimes C)$.

**⟨1⟩1.** For $y\in\operatorname{Irr}$ choose an isometry $v:y\to B$ and put $f_0=\epsilon_L\otimes v\otimes\epsilon_R:y\to A\otimes B\otimes C$. The generated algebra $\mathcal G$ contains $f_0f_0^*$.

**Proof.** $f_0f_0^*=(\epsilon_L\epsilon_L^*\otimes vv^*\otimes1_C)(1_{A\otimes B}\otimes\epsilon_R\epsilon_R^*)$, a product of generators.

**⟨1⟩2.** $\mathcal Gf_0$ is dense in $\operatorname{Hom}(y,A\otimes B\otimes C)$.

**Proof.** The maps $(g\otimes h)w$ with $w:y\to s\otimes t$, $g:s\to A\otimes B$, $h:t\to C$ and $s,t\in\operatorname{Irr}$ have dense span. Choose an isometry $b:s\to B$. The element $G_2=((b\otimes h)w)(v\otimes\epsilon_R)^*$ of $\operatorname{End}(B\otimes C)$ satisfies $(1_A\otimes G_2)f_0=\epsilon_L\otimes(b\otimes h)w$. The element $G_1=g(\epsilon_L\otimes b)^*$ of $\operatorname{End}(A\otimes B)$ then gives $(G_1\otimes1_C)(1_A\otimes G_2)f_0=(g\otimes h)w$.

**⟨1⟩QED.** By ⟨1⟩1 and ⟨1⟩2 the weak closure $\mathcal G''$ contains $ff'^*$ for all $f,f'\in\operatorname{Hom}(y,A\otimes B\otimes C)$ and all $y$. These span a weakly dense subspace of $\bigoplus_yB(\operatorname{Hom}(y,A\otimes B\otimes C))$.

**Lemma E.** *Input.* $[0,1]=L\cup M\cup R$ with consecutive intervals of positive length, $A,B,C$ as in Lemma A, and normal unital representations $\rho$ of $\mathcal A_{\mathcal C}(L\cup M)$ and $\rho'$ of $\mathcal A_{\mathcal C}(M\cup R)$ on a separable space $H$. They agree on $\mathcal A_{\mathcal C}(M)$, and $\rho(\mathcal A_{\mathcal C}(J))$ commutes with $\rho'(\mathcal A_{\mathcal C}(J'))$ for $J\subset L\cup M$, $J'\subset M\cup R$ with disjoint interiors. *Output.* There is a unique normal representation of $\mathcal A_{\mathcal C}([0,1])$ on $H$ that restricts to $\rho$ and $\rho'$.

**⟨1⟩1.** Uniqueness holds.

**Proof.** Lemma A and normality.

**⟨1⟩2.** $H=\operatorname{Hom}(1,W'\otimes B\otimes C)$ for some $W'\in\mathcal C_{\mathsf H}$, with $\rho'(G)=1_{W'}\otimes G$.

**Proof.** Lemma R for $F=B\otimes C$.

**⟨1⟩3.** Let $p=\rho'(1_B\otimes\epsilon_R\epsilon_R^*)$. Then $pH=\operatorname{Hom}(1,W'\otimes B)$, it is invariant under $\rho$, and there are $W\in\mathcal C_{\mathsf H}$ and a unitary $\theta:W\otimes A\to W'$ such that $\rho(G)=1_W\otimes G$ on $pH=\operatorname{Hom}(1,W\otimes A\otimes B)$ after identification by $\theta$.

**Proof.** The first claim is ⟨1⟩2. The projection lies in $\rho'(\mathcal A_{\mathcal C}(R))$, so it commutes with $\rho$ by the locality hypothesis. By Lemma R for $F=A\otimes B$ the representation $\rho$ on $pH$ is $\operatorname{Hom}(1,W\otimes A\otimes B)$. Its restriction to $\operatorname{End}(B)$ agrees with that of $\rho'$, so Lemma R for $F=B$ gives a unique unitary $\theta$.

**⟨1⟩4.** Identify $W'=W\otimes A$ by $\theta$ and let $\sigma(G)=1_W\otimes G\otimes1_C$ for $G\in\operatorname{End}(A\otimes B)$. Let $M=M_1\cup M_2$ with $M_1$ before $M_2$, both of positive length. Then $\rho=\sigma$ on $\mathcal A_{\mathcal C}(L\cup M_1)$.

**Proof.** Both agree on $pH$ by ⟨1⟩3. Both commute with $\rho'(\mathcal A_{\mathcal C}(M_2\cup R))$, for $\rho$ by locality and for $\sigma$ by its form. The span of $\rho'(\mathcal A_{\mathcal C}(M_2\cup R))pH$ is dense in $H$, because $1\otimes\epsilon_R\epsilon_R^*$ has central support $1$ in $\operatorname{End}(F(M_2)\otimes C)$, as $F(M_2)$ contains every simple object.

**⟨1⟩5.** $\rho=\sigma$ on $\mathcal A_{\mathcal C}(L\cup M)$.

**Proof.** Put $K=L\cup M$ and choose diffeomorphisms $\varphi_n$ of $K$ onto $K_n=L\cup M_1^{(n)}$ that converge to the identity as embeddings, with remainder $M_2^{(n)}$ shrinking to a point. Let $P_n=1\otimes\epsilon\epsilon^*$ be the projection onto configurations with no point in $M_2^{(n)}$, and $w_n=u_{\varphi_n}\otimes\epsilon:F(K)\to F(K_n)\otimes F(M_2^{(n)})=F(K)$, an isometry with range projection $P_n$. On each $L^2(\Delta_m(K))$ one has $P_n\to1$ and $w_n\to1$ strongly, by dominated convergence and by continuity of the transport of half-densities. Hence $w_n^*\to1$ strongly too, since $\|w_n^*\xi-\xi\|=\|w_n^*(\xi-w_n\xi)\|$. For $a\in\mathcal A_{\mathcal C}(K)$ the elements $a_n=\mathcal A_{\mathcal C}(\varphi_n)(a)\in\mathcal A_{\mathcal C}(K_n)$ satisfy $a_nP_n=w_naw_n^*$ and $\|a_n\|\le\|a\|$, so $a_n=w_naw_n^*+a_n(1-P_n)\to a$ strongly. Both $\rho$ and $\sigma$ are normal and agree on $a_n$ by ⟨1⟩4.

**⟨1⟩QED.** $G\mapsto1_W\otimes G$ on $\operatorname{End}(A\otimes B\otimes C)$ restricts to $\rho'$ by ⟨1⟩2 and ⟨1⟩3 and to $\rho$ by ⟨1⟩5. Uniqueness is ⟨1⟩1.

**Remark C.** Step ⟨1⟩5 also shows $\mathcal A_{\mathcal C}([0,s])=\bigvee_n\mathcal A_{\mathcal C}([1/n,s])$, and the same at the other end.

## 4. Proof of Theorem T

**⟨1⟩1.** Item 1 holds.

> **⟨2⟩1.** $\mathcal A_{\mathcal C}$ is a functor into von Neumann algebras with injective normal maps, and (i) and (iii) hold, also for touching intervals.
>
> **Proof.** Functoriality is (F1)–(F3). For $J_1,J_2\subset K$ with disjoint interiors write $F(K)=F(L)\otimes F(J_1)\otimes F(M)\otimes F(J_2)\otimes F(R)$, with $J_1$ first. The two algebras act on different tensor factors and commute. As a representation of $\operatorname{End}F(J_1)\otimes_{\rm alg}\operatorname{End}F(J_2)$ the space $\operatorname{Hom}(z,F(K))$ is $\bigoplus_{x,y}H_x(J_1)\otimes H_y(J_2)\otimes\operatorname{Hom}(z,F(L)\otimes x\otimes F(M)\otimes y\otimes F(R))$, which is normal on the spatial tensor product.
>
> **⟨2⟩2.** (iv) and continuity hold.
>
> **Proof.** For $\varphi\in\operatorname{Diff}^+(I)$, $u_\varphi\in\operatorname{End}F(I)=\mathcal A_{\mathcal C}(I)$ and $\mathcal A_{\mathcal C}(\varphi)=\operatorname{Ad}u_\varphi$. By (F2) $\varphi\mapsto u_\varphi$ is strongly continuous on each $H_x(I)$, so $\varphi\mapsto\operatorname{Ad}u_\varphi$ is pointwise norm continuous on the predual. Use Remark 1.5 of (N).
>
> **⟨2⟩3.** For $F\in\mathcal C_{\mathsf H}$ the map $\bigoplus_xH_x\otimes\overline{H_x}\to\operatorname{Hom}(1,\bar F\otimes F)$, $f\otimes\bar g\mapsto d_x^{-1/2}(\bar g\otimes f)R_x$, is unitary. It carries the left action of $a\in\operatorname{End}F$ on $L^2(\operatorname{End}F)$ to $1\otimes a$ and the right action of $b$ to $\overline{b^*}\otimes1$.
>
> **Proof.** $L^2(\bigoplus_xB(H_x))$ is the sum of the Hilbert–Schmidt spaces $H_x\otimes\overline{H_x}$. The map is isometric since $R_x^*(\overline{g'^*g}\otimes f'^*f)R_x=d_x\overline{\langle g',g\rangle}\langle f',f\rangle$, and onto since $\operatorname{Hom}(1,\bar y\otimes x)=0$ for $y\ne x$ and is spanned by $R_x$ for $y=x$. The left action is clear. The right action sends $|f\rangle\langle g|$ to $|f\rangle\langle b^*g|$, and $\overline{b^*g}=\overline{b^*}\,\bar g$.
>
> **⟨2⟩4.** (v) holds.
>
> **Proof.** Let $J\subsetneq I$ contain the initial point $p$ of $I$. By ⟨2⟩3 and (F3), $L^2(\mathcal A_{\mathcal C}(I))=\operatorname{Hom}(1,F(\bar I)\otimes F(I))$, where $\bar I\cup_pI$ is an interval with $\bar I$ first. The algebra $\mathcal A_{\mathcal C}(\bar J\cup_pJ)=\operatorname{End}(F(\bar J)\otimes F(J))$ acts on it through the adjacent tensor factors $F(\bar J)$ and $F(J)$. This restricts to the left action of $\mathcal A_{\mathcal C}(J)$ and to the right action of $\mathcal A_{\mathcal C}(J)$, read as $\mathcal A_{\mathcal C}(\bar J)$. If $p$ is the final point of $I$, apply the rotation $r_{F(\bar I)}$ of (Rot). It is unitary onto $\operatorname{Hom}(1,F(I)\otimes F(\bar I))$ and by naturality commutes with $\operatorname{End}F(I)$ and $\operatorname{End}F(\bar I)$. Now $F(I)=F(I\setminus J)\otimes F(J)$ and $F(\bar I)=F(\bar J)\otimes F(\overline{I\setminus J})$, so $F(J)$ and $F(\bar J)$ are adjacent and $\mathcal A_{\mathcal C}(J\cup_p\bar J)=\operatorname{End}(F(J)\otimes F(\bar J))$ acts through them, with the same two restrictions. The spaces depend only on the measure class, so the choice of smooth structure on $\bar J\cup_pJ$ has no effect.
>
> **⟨2⟩QED.** By ⟨2⟩1, ⟨2⟩2 and ⟨2⟩4. The last sentence of item 1 is ⟨1⟩1 of Lemma R, since every $H_x(I)\neq0$.

**⟨1⟩2.** Item 2 holds.

**Proof.** The first claim is Lemma A. For the second, let $I=I_1\cup I_2$ touch in one point. If $\operatorname{Irr}=\{1\}$, then $\mathcal A_{\mathcal C}(I)=B(H_1(I_1)\otimes H_1(I_2))$ is generated by the two factors. Otherwise let $p$ be the central projection of $\mathcal A_{\mathcal C}(I_1)$ on the unit component. It is central in $\mathcal A_{\mathcal C}(I_1)\vee\mathcal A_{\mathcal C}(I_2)$. On $\operatorname{Hom}(1,F(I_1)\otimes F(I_2))=\bigoplus_xH_x(I_1)\otimes H_{\bar x}(I_2)$, up to scaling, it is neither $0$ nor $1$, while $\mathcal A_{\mathcal C}(I)$ acts irreducibly there.

**⟨1⟩3.** Item 3 holds.

> **⟨2⟩1.** Let $S_q=[0,1]$ be the circle cut at $q$. Every soliton extends uniquely to a normal representation of $\mathcal A_{\mathcal C}(S_q)$.
>
> **Proof.** Commutation of $\rho(\mathcal A_{\mathcal C}(J))$ and $\rho(\mathcal A_{\mathcal C}(J'))$ for disjoint interiors is clear if a proper subinterval of $[0,1]$ contains both. Otherwise $J=[0,s]$ and $J'=[s',1]$ with $s\le s'$, and Remark C reduces it to $[1/n,s]$ and $[s',1]$. So Lemma E applies to $[0,s]$ and $[r,1]$ for each $r<s$. The extension does not depend on $(r,s)$: enlarging the pair gives an extension that restricts to the same data, and uniqueness applies. Every proper closed subinterval lies in some $[0,s]$ or $[r,1]$ with $s<1$, $r>0$.
>
> **⟨2⟩2.** The category of solitons is equivalent to $\mathcal C_{\mathsf H}$ by $W\mapsto H_W=\operatorname{Hom}(1,W\otimes F(S_q))$.
>
> **Proof.** ⟨2⟩1 and Lemma R. Morphisms of solitons commute with $\mathcal A_{\mathcal C}(S_q)$ by Lemma A.
>
> **⟨2⟩3.** Let $S_q=J\cup J'$, $U=F(J)$, $V=F(J')$. Connes fusion $H\boxtimes K$, the completion of $\operatorname{Hom}_{\mathcal A_{\mathcal C}(J)}(H_1,H)\otimes_{\mathcal A_{\mathcal C}(J')}K$ with $\langle g\otimes\xi,g'\otimes\xi'\rangle=\langle\xi,(g^*g')\xi'\rangle$, satisfies $H_W\boxtimes H_{W'}\cong H_{W\otimes W'}$, naturally and associatively, as representations of $\mathcal A_{\mathcal C}(J)$ and $\mathcal A_{\mathcal C}(J')$.
>
> **Proof.** By (Rot) in the factor $V$, taken in inverse, $H_W=\operatorname{Hom}(1,V\otimes W\otimes U)$. By Lemma R, mirrored, maps $H_1\to H_W$ commuting with $\operatorname{End}(U)$ are $g\otimes1_U$ with $g\in\operatorname{Hom}(V,V\otimes W)$, and $g^*g'\in\operatorname{End}(V)=\mathcal A_{\mathcal C}(J')$. The map $g\otimes\xi\mapsto(g\otimes1_{W'\otimes U})\xi$ into $\operatorname{Hom}(1,V\otimes W\otimes W'\otimes U)$ is isometric by the displayed inner product. It has dense range: a vector $(k\otimes1)\eta$ with $\eta\in\operatorname{Hom}(1,z\otimes W'\otimes U)$ and $k:z\to V\otimes W$, $z\in\operatorname{Irr}$, is the image of $(kb^*)\otimes(b\otimes1)\eta$ for any isometry $b:z\to V$, and such vectors are total. Associativity is composition of morphisms.
>
> **⟨2⟩QED.** By ⟨2⟩2 and ⟨2⟩3.

**⟨1⟩4.** Item 4 holds.

> **⟨2⟩1.** Notation. For distinct $r,s\in S^1$ write $S_r=[r,s]\cup[s,r]$, $U=F([r,s])$, $V=F([s,r])$, so $F(S_r)=U\otimes V$ and $F(S_s)=V\otimes U$. For $(W,e)\in Z(\mathcal C)_{\mathsf H}$ define the unitary
> $$T_{sr}=r_U\circ(e_U\otimes1_V):\operatorname{Hom}(1,W\otimes U\otimes V)\to\operatorname{Hom}(1,W\otimes V\otimes U).$$
> It commutes with $\operatorname{End}(U)$ and $\operatorname{End}(V)$, and $T_{ts}T_{sr}=T_{tr}$ if $r,s,t$ are in cyclic order.
>
> **Proof.** Naturality of $e$ and of rotation gives the first claim. For the second write $[r,t]=[r,s]\cup[s,t]$ with $U_1,U_2$ and use $e_{U_1\otimes U_2}=(1\otimes e_{U_2})(e_{U_1}\otimes1)$ and $r_{U_1\otimes U_2}=r_{U_2}r_{U_1}$, moving $e_{U_2}$ through $r_{U_1}$ by naturality.
>
> **⟨2⟩2.** Fix $r$. On $H=\operatorname{Hom}(1,W\otimes F(S_r))$ put $\rho_I(a)=T_{sr}^*(1_W\otimes a)T_{sr}$ for any $s\notin\mathring I$, with $T_{rr}=1$. This is well defined and makes $H$ a sector $\Sigma(W,e)$.
>
> **Proof.** Let $s,s'$ both lie outside $\mathring I$. Then $I$ lies in one of the two arcs between $s$ and $s'$. If $r,s,s'$ are in cyclic order, $T_{s'r}=T_{s's}T_{sr}$ and $T_{s's}$ commutes with $\mathcal A_{\mathcal C}(I)$ by ⟨2⟩1. If the order is $r,s',s$, exchange the names. The same applies when $s'=r$. For $J\subset I$ one $s$ serves both, so $\rho_I$ restricts to $\rho_J$.
>
> **⟨2⟩3.** $\Sigma$ is fully faithful.
>
> **Proof.** A morphism $\Sigma(W,e)\to\Sigma(W',e')$ commutes with $\mathcal A_{\mathcal C}(S_r)$, so it is $g\otimes1$ with $g:W\to W'$ by Lemma R. It commutes with the action of $\mathcal A_{\mathcal C}(S_s)$ if and only if $T'_{sr}(g\otimes1)T_{sr}^*=g'\otimes1$ for some $g'$, that is $e'_U(g\otimes1_U)=(1_U\otimes g')e_U$. Composing with $\epsilon:1\to U$ and $e_1=1$ gives $g'=g$. Since $U$ contains every simple object, this says $e'_x(g\otimes1_x)=(1_x\otimes g)e_x$ for all $x$. Conversely such $g$ gives a morphism for every $s$.
>
> **⟨2⟩4.** Let $H$ be any sector. For each $r$ there are $W_r\in\mathcal C_{\mathsf H}$ and an identification $H=\operatorname{Hom}(1,W_r\otimes F(S_r))$ of representations of $\mathcal A_{\mathcal C}(S_r)$. For $r\ne s$ the identity of $H$ is $r_U\circ(\varphi^{rs}_U\otimes1_V)$ for a unique unitary $\varphi^{rs}_U:W_r\otimes U\to U\otimes W_s$, which satisfies $\varphi^{rs}_U(1\otimes a)=(a\otimes1)\varphi^{rs}_U$ for $a\in\operatorname{End}(U)$. For $r,t,s$ in cyclic order, $U_1=F([r,t])$ and $U_2=F([t,s])$,
> $$\varphi^{rs}_{U_1\otimes U_2}=(1_{U_1}\otimes\varphi^{ts}_{U_2})(\varphi^{rt}_{U_1}\otimes1_{U_2}).$$
>
> **Proof.** The first claim is ⟨1⟩3. The identity map composed with $r_U^{-1}$ is a unitary $\operatorname{Hom}(1,W_r\otimes U\otimes V)\to\operatorname{Hom}(1,U\otimes W_s\otimes V)$ commuting with $\operatorname{End}(V)$, so Lemma R for $F=V$ gives $\varphi^{rs}_U$. It commutes with $\operatorname{End}(U)$ since the identity does. The cocycle identity is the uniqueness in Lemma R applied to $\mathrm{id}=\mathrm{id}\circ\mathrm{id}$, with the multiplicativity of rotation.
>
> **⟨2⟩5.** Let $\kappa_{rs}:W_r\to W_s$ be defined by $\varphi^{rs}_U(1\otimes\epsilon)=(\epsilon\otimes1)\kappa_{rs}$. It is a unitary, $\kappa_{rs}=\kappa_{ts}\kappa_{rt}$ for $r,t,s$ in cyclic order, and $e_x=(f^*\otimes\kappa_{rs}^{-1})\varphi^{rs}_U(1\otimes f)$, for an isometry $f:x\to U$, is a unitary half-braiding on $W_r$ that depends neither on $f$ nor on $s$.
>
> **Proof.** $\varphi^{rs}_U$ intertwines $1\otimes ff^*$ with $ff^*\otimes1$, so $\kappa_{rs}$ and $e_x$ are unitary. Intertwining $f'f^*$ gives independence of $f$, and naturality for morphisms between simple objects. The cocycle identity composed with $\epsilon\otimes\epsilon$ gives the relation for $\kappa$. Put $e^{rs}_U=(1\otimes\kappa_{rs}^{-1})\varphi^{rs}_U$ and $\tilde e^{ts}_{U_2}=(1\otimes\kappa_{rt}^{-1})e^{ts}_{U_2}(\kappa_{rt}\otimes1)$, a map on $W_r\otimes U_2$. The cocycle identity becomes $e^{rs}_{U_1\otimes U_2}=(1\otimes\tilde e^{ts}_{U_2})(e^{rt}_{U_1}\otimes1)$. Composing with $f\otimes\epsilon$ shows that $s$ and $t$ give the same $e_x$, and any two points other than $r$ are comparable in the cyclic order from $r$. Composing with $\epsilon\otimes f$ shows that $\tilde e^{ts}$ also gives $e$. Composing with $(f_1\otimes f_2)w$ for isometries $f_1:x\to U_1$, $f_2:y\to U_2$, $w:z\to x\otimes y$ gives $e_{x\otimes y}=(1_x\otimes e_y)(e_x\otimes1_y)$ on every $z\subset x\otimes y$.
>
> **⟨2⟩6.** $H\cong\Sigma(W_r,e)$.
>
> **Proof.** Both spaces are $\operatorname{Hom}(1,W_r\otimes F(S_r))$ with the same action of $\mathcal A_{\mathcal C}(S_r)$. For $s\neq r$ the action of $\mathcal A_{\mathcal C}(S_s)$ on $H$ is transported by $r_U(\varphi^{rs}_U\otimes1)=(\kappa_{rs}\otimes1)T_{sr}$, and $\kappa_{rs}\otimes1$ commutes with $1\otimes\mathcal A_{\mathcal C}(S_s)$.
>
> **⟨2⟩QED.** By ⟨2⟩2, ⟨2⟩3 and ⟨2⟩6, $\Sigma$ is an equivalence. Its restriction to solitons at $r$ is $(W,e)\mapsto W$.

**⟨1⟩5.** Item 5 holds.

**Proof.** The vacuum sector is $\Sigma(1,1)$, which is $\bigoplus_nL^2(\Delta_n(S_r))\otimes\operatorname{Hom}(1,X^{\otimes n})$ with configurations on the circle glued across $r$ by rotation of tensor factors. By (F2) $\operatorname{Diff}^+(S^1)$ acts by transport of half-densities and the empty configuration is invariant. Since $1\subset X$, the summand $n=1$ contains $L^2(S^1)$ with the rotation action, whose generator has spectrum $\mathbb Z$.

**⟨1⟩6.** Item 6 holds.

> **⟨2⟩1.** *A full turn commutes with the cut algebra.* For $r\ne s$ the unitary $T_{rs}T_{sr}$ on $\operatorname{Hom}(1,W\otimes F(S_r))$ commutes with $\mathcal A_{\mathcal C}(S_r)$. Hence $T_{sr}$ carries the sector $\Sigma(W,e)$ realised at the cut $r$ to the one realised at the cut $s$.
>
> **Proof.** By the computation of ⟨1⟩4⟨2⟩1, $T_{rs}T_{sr}=r_F\circ e_F$ with $F=F(S_r)$, and $r_Fe_F(1_W\otimes a)=r_F(a\otimes1_W)e_F=(1_W\otimes a)r_Fe_F$ for $a\in\operatorname{End}(F)$. For the second claim let $a\in\mathcal A_{\mathcal C}(I)$ and $t\notin\mathring I$. We need $T_{sr}T_{tr}^*(1\otimes a)T_{tr}T_{sr}^*=T_{ts}^*(1\otimes a)T_{ts}$, with $T_{rr}=T_{ss}=1$. If $t=s$ this is trivial. If $r,s,t$ are in cyclic order, $T_{tr}=T_{ts}T_{sr}$. If $t=r$ or $r,t,s$ are in cyclic order, $T_{sr}=T_{st}T_{tr}$, and the claim is that the full turn $T_{ts}T_{st}$ commutes with $1\otimes a$, which is the first claim at the cut $t$.
>
> **⟨2⟩2.** Let $H=\Sigma(Z,e)$ be irreducible, realised at the cut $r$, and let $R_\theta$ be the rotation by $\theta$, $0<|\theta|<2\pi$. Let $V_\theta$ be the unitary on $H$ given by transport of half-densities $F(S_r)\to F(S_{r+\theta})$ followed by $T_{r+\theta,r}^*$. Then $\operatorname{Ad}V_\theta$ implements $R_\theta$ on all $\mathcal A_{\mathcal C}(I)$.
>
> **Proof.** Transport commutes with the maps $T$, which are built from $e$ and rotation only. So by (F2) it carries the sector at the cut $r$ to the one at the cut $r+\theta$ and $a$ to $\mathcal A_{\mathcal C}(R_\theta)(a)$. Apply ⟨2⟩1.
>
> **⟨2⟩3.** Choose $n\ge1$ with $\operatorname{Hom}(1,Z\otimes X^{\otimes n})\neq0$. For $k\in\mathbb Z$ let $w_k$ be multiplication by $\exp(ik\sum_jt_j)$ on the $n$-point component of $H$, with $t_j$ the angles. Then $V_\theta w_kV_\theta^*=e^{-ikn\theta}w_k$ on that component.
>
> **Proof.** Such $n$ exists because $X$ contains the dual of every simple summand of $Z$. The function is well defined on configurations on the circle. On $U\otimes V$ it is a product of an element of $\operatorname{End}(U)$ and one of $\operatorname{End}(V)$, so it commutes with $T$ by ⟨1⟩4⟨2⟩1, and transport by $R_\theta$ replaces $t_j$ by $t_j-\theta$.
>
> **⟨2⟩4.** If $W_\theta=e^{i\theta L}$ implements the rotations on $H$, then for small $|\theta|$ $W_\theta=\chi(\theta)V_\theta$ with scalars $\chi(\theta)$, and $L$ is unbounded below.
>
> **Proof.** $V_\theta^*W_\theta$ commutes with all $\mathcal A_{\mathcal C}(I)$, so it is a scalar by irreducibility. Hence $W_\theta$ preserves the $n$-point component and $W_\theta w_kW_\theta^*=e^{-ikn\theta}w_k$ for small $\theta$, and by the group law for all $\theta$. So $w_k$ shifts the spectrum of $L$ on that component by $-kn$, for every $k\in\mathbb Z$.
>
> **⟨2⟩QED.** By ⟨2⟩4.

**⟨1⟩QED.** Steps ⟨1⟩1 to ⟨1⟩6.

## 5. What this says about UR0, and what it does not

- **Reach.** Theorem T has no analytic input. As the review says, any family with $F(I_1\cup I_2)=F(I_1)\otimes F(I_2)$ and every simple object in every $F(I)$ gives Lemmas R, A, E and items 2 to 4. The theorem shows that the topological requirements of UR0 are consistent. That was not in doubt, because the tube algebra has the representation category $Z(\mathcal C)$. The analytic requirements are the whole difficulty.
- **What fails.** Strong additivity and irreducibility for $\mathcal C\not\simeq\mathsf{Vec}$, type III, and positive energy. By item 6 no choice of sector repairs the energy. By [S1](solitons.md) and [N1](../fable/not-solitons.md) a net whose interval algebras have no minimal projection never has solitons $\mathcal C\otimes\mathsf{Hilb}$, so the solitons have to change.
- **Withdrawn.** An earlier version said that the translation flow leaves no free parameter and that only positive energy is missing. The flow is fixed, but a ground state lives on a translation-invariant subnet on which the flow is norm continuous. The choice of that subnet takes the place of the choice of a Hamiltonian. For $\mathcal C=\mathsf{Vec}$ different subnets give different theories.
- **Open.** For arbitrary $\mathcal C$, name a translation-invariant C*-subnet of $\mathcal A_{\mathcal C}$ with a ground state or a thermal state of the shift, and compute its sectors. By item 6 the state is not a vector state of an irreducible sector of $\mathcal A_{\mathcal C}$ with the energy bounded below. See [ground-state.md](ground-state.md) for what such a state gives.

**Not checked.** In item 3 the fusion is computed as a representation of the two half-circle algebras. Its soliton structure is the one carried over by the natural isomorphism. For strongly additive nets it is determined by the two algebras, and here it is not. The braiding on sectors is not derived from an independent definition of fusion on the circle, since without strong additivity that definition needs care. Item 4 gives the category, the forgetful functor and hence the centre of the solitons.
