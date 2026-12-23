# What can a connected family of local faces force?

*23 December 2026. PR177, outputs PW4–PW6, by Claude Opus 5.6. [Guide, scope and limits](README.md) · [Certificate, PW1–PW3](certificate.md)*

**Question.** One hopes to find a member with a floor for $\kappa$ by leaving the set of contracting rules, by joining two different rules, or by tuning a signal to an intermediate value at every size. When can this end in a summable member, whose limit is a constant record with several vacua?

**Answer.** Take a compact family and suppose that at infinitely many sizes some member has not yet contracted, that one number bounds its heat at the past sizes, and that its unit ground is simple there with one margin. Then some member has a floor (PW4(iii)). Without the margin this fails, on the given category and even for positive definite faces (PW6). On a chosen orbit, any compact family of summable faces can be coned off through faces that are summable there, after one vacancy is added to the strand (PW5).

**Scope.** All faces here are local and act on the given category. PW5 and PW6 exhibit **summable** members only. They are counterexamples to a method of proof. They do not show that faces with a floor are absent, on any strand, and they are no obstruction to local rules.

## 1. Inputs and notation

$\mathcal C$, $\mathcal D$, $C$, data (F), $\varepsilon_n$, $\kappa_n$, $\gamma_n$, $w_n$, $q_n$, $Q_n$, $\ell_p$ are as in [certificate.md §1](certificate.md#1-inputs-and-notation). $\mathcal N=\{\nu2^k:k\ge0\}$, $\nu\ge4$ even, and $W(n,m)=e^{-fnm}Z_1(n,m)$. An orbit is *summable* if $\sum_k\gamma_{\nu2^k}<\infty$. Then it has the limit vector $v=Cv$ of HF4(iii). $v^0_p=\dim\operatorname{Hom}(Fp,1)$. $\varepsilon_0=\varepsilon_0(\mathcal C)$ is the constant of VR3. $\alpha_n(K)=\log\frac{Z_1(n,Kn)}{Z_1(Kn,n)}$.

**Faces.** A *strand* $u$ is a nonzero object with a symmetric standard cup $R_u:1\to uu$, that is, one map serves as both standard cups. $S$ is the quarter turn on $\operatorname{End}(uu)$. A *face* on $u$ is $F\in\operatorname{End}(uu)$ with $F\ge0$ and $S(F)=F$. Its transfers on $K_{p,n}=\operatorname{Hom}(Fp,u^{2n})$ are $T_{p,n}=A^{1/2}BA^{1/2}$ of [VR0(iv)](../vacuum-return/closed.md#1-families-of-transfers), where $A$ and $B$ are the products of the $n$ translates of $F$ on the pairs $(1,2),(3,4),\dots$ and $(2,3),\dots,(2n,1)$. They satisfy the exact turn at all pairs of even sizes, by VR0 ⟨1⟩4. This does not use that $uu$ generates. If $T_n\ne0$ for the sizes in question, they are data (F). A face is *summable on* $\mathcal N$ if its transfers do not vanish there and the orbit is summable.

| Input | Statement used |
|---|---|
| [VR0(ii),(iv)](../vacuum-return/closed.md#1-families-of-transfers) and ⟨1⟩4 there | The joint norm is attained in the unit puncture. Faces give the turn. $S(1)=R_uR_u^*$, $S(R_uR_u^*)=1$ |
| [VR2(ii)](../vacuum-return/closed.md#3-a-gap-in-kappa-and-what-closed-conditions-cannot-do) | $v^0=Cv^0$, $v^0_1=1$. There is $w$ with $1\oplus w$ a strand and $(1\oplus w)^{\otimes2}$ generating. The projection $F^0$ onto $1\otimes1$ is a face on $1\oplus w$, and its $T_{p,n}$ is a projection of rank $v^0_p$ with range $\operatorname{Hom}(Fp,1^{2n})$ |
| [VR3](../vacuum-return/doubling.md#1-the-inequality), [VR3.1(iii)](../vacuum-return/doubling.md#2-all-aspect-ratios-the-limit-vector-and-openness) | $1+\varepsilon_{2n}=e^{\gamma_n}q_n(2n)$. If $\varepsilon_n\le\varepsilon_0$ then $\varepsilon_{2^kn}\le(0.28)^k\varepsilon_n$. In a continuous family $\{\varepsilon_n<\varepsilon_0\}$ is open and the limit vector is locally constant on it |
| [HF1(3)](../heat-windows/proof.md#3-hf1-the-growth-of-the-heat), [HF4](../heat-windows/proof.md#6-hf4-summable-and-non-summable-orbits), [HF5(i),(ii)](../heat-windows/proof.md#7-hf5-compact-families-without-a-common-heat-bound), [HF6 ⟨1⟩1](../heat-windows/proof.md#8-hf6-what-a-joint-sum-below-its-constant-value-gives-without-heat), [HF7.1](../heat-windows/local-rules.md#1-hf7-a-rule-on-the-given-category) | Growth of $w_n$. Summable means bounded heat and $\kappa_n\to0$. The summable set is open, with uniform bounds on a compact family of summable members. $Q_n(Kn)\ge\mathcal De^{-K\kappa_n}$. The set $\mathcal X_u(\eta,R_0)$ |
| [CF3](../casimir-floor/proof.md#5-cf3-the-floor) | With heat at most $E$, (Floor) with $\theta_1^{\rm CF3}(\mathcal C,E)$ or (Decay) |
| [A1](../../annulus-lattice.md#2-results) items 1, 2, 4 | The bend $L$, its covariance for coupons, and the full turn $\theta_p^{-1}$ |
| [PR160 P.1](../intermediate-sizes/progression.md#2-from-the-orbit-to-every-size), [PR164 T1](../charged-windows/light.md#2-t1-a-charge-is-light-in-every-window-or-confined) | Used **only** in PW6(v) |

## 2. PW4. Failure to contract as a signal

**Output PW4.** *(i) Let an orbit with data (F) be summable with limit vector $v$. Then $\varepsilon_{2n}\to v_1-1$ along $\mathcal N$. If $v_1=1$, then $\varepsilon_n<\varepsilon_0$ at all late sizes. If $v_1\ge2$, then $\varepsilon_n>\varepsilon_0$ at **every** $n\in2\mathcal N$.*

*(ii) Let $\varepsilon_n>\varepsilon_0$ at every $n\in2\mathcal N$. Then the orbit is exactly one of these. (a) Summable with $v_1\ge2$. (b) Of bounded heat with a positive lower bound on $\kappa$. (c) Non-summable with unbounded heat.*

*(iii) Let $\mathcal X$ be a compact continuous family as in HF5 on $\mathcal N$. Fix $E<\infty$, $K=2^J\ge2$ and $0<\delta\le1$. Suppose that for infinitely many $n\in2\mathcal N$ there is one $x_n\in\mathcal X$ with $\varepsilon_n(x_n)\ge\varepsilon_0$, with $\varepsilon_m(x_n)\le E$ for all $m\in2\mathcal N$, $m\le n$, and with $q_m(Km;x_n)\le2-\delta$ for all $m\in\mathcal N$, $m\le n$. Then every cluster point $x$ has $\varepsilon_0\le\varepsilon_m(x)\le E$ for all $m\in2\mathcal N$, and $q_m(Km;x)\le2-\delta$ and $\kappa_m(x)>\theta_1^{\rm CF3}(\mathcal C,E)$ for all $m\in\mathcal N$.*

**⟨1⟩1.** (i) holds.

**Proof.** By HF4(iii) at aspect $2$, $q_n(2n)\to v_1$, and $\gamma_n\to0$. So $1+\varepsilon_{2n}=e^{\gamma_n}q_n(2n)\to v_1$. If $\varepsilon_n\le\varepsilon_0$ at one size, VR3 gives $\varepsilon_{2^kn}\to0$, hence $v_1=1$.

**⟨1⟩2.** (ii) holds.

**Proof.** If the orbit is summable, (i) gives $v_1\ge2$. If it is not summable, its heat is unbounded or bounded. In the second case HF4(ii) gives the lower bound.

**⟨1⟩3.** In (iii) every cluster point $x$ satisfies the bounds on $\varepsilon_m$ and $q_m(Km)$.

**Proof.** If $\varepsilon_m(x_n)<\varepsilon_0$ for some $m\in2\mathcal N$, $m\le n$, VR3 would give $\varepsilon_n(x_n)<\varepsilon_0$. So $\varepsilon_0\le\varepsilon_m(x_n)\le E$ for all these $m$. For fixed $m$ the functions $\varepsilon_m$ and $q_m(Km)=\lambda_m^{-Km}\operatorname{Tr}T_{1,m}^{Km}$ are continuous on $\mathcal X$, and the closed conditions hold at $x_n$ for all $n\ge m$ in the given set.

**⟨1⟩4. QED.** Suppose $x$ in (iii) is summable. By HF4(iii) at aspect $K$, $v_1=\lim q_m(Km;x)\le2-\delta$, so $v_1=1$, and $\varepsilon_{2m}(x)\to0$ by (i). This contradicts ⟨1⟩3. So $x$ is not summable. Its heat is at most $E$. If (Decay) of CF3 held, then $\kappa_m\to0$ and HF4(i) would make $x$ summable. So (Floor) holds.

**Relation to HF9.** The signal $\kappa_n(x_n)\ge n^{-r}$ of HF9(i) is replaced by $\varepsilon_n(x_n)\ge\varepsilon_0$. Neither implies the other at one size. The new signal is needed at the size $n$ only, and it holds automatically at every member that never contracts. The price is the bound on $q_m(Km)$ at past sizes, which concerns the unit puncture only. PW4 says nothing about charges. No family is shown to have such witnesses.

## 3. PW5. Coning off a family of summable faces

**Output PW5.** *Let $X$ be a nonempty compact topological space, $x\mapsto F_x$ a continuous family of faces on a strand $u_0$, and $F^1$ a face on a strand $u_1$. Let $F^1$ and all $F_x$ be summable on $\mathcal N$. Let $u=u_0\oplus u_1$ with the cup $R=R_{u_0}+R_{u_1}$ and*
$$
 F_{x,t,s}=(1-t)F_x\oplus tF^1+s(1+RR^*),\qquad x\in X,\ t\in[0,1],\ s\ge0 .\tag{1}
$$
*(i) Every $F_{x,t,s}$ is a face on $u$, and $F_{x,t,s}\ge s$. At $t=1$ it does not depend on $x$.*

*(ii) There is $s_0>0$, one number for all $(x,t)$, such that $F_{x,t,s}$ is summable on $\mathcal N$ for all $(x,t)\in X\times[0,1]$ and $0\le s\le s_0$. On this set one number bounds the heat at all sizes of $2\mathcal N$. For each $r\in\mathbb N$ there is $A_r$ with $\sup\kappa_n\le A_rn^{-r}$ for all $n\in\mathcal N$, and $\sup\lvert\alpha_n(K)\rvert\to0$ for each $K$. For all $n\in\mathcal N$ and all dyadic $K\ge2$*
$$
 \inf_{x,t,s}Q_n(Kn)\ge\mathcal D\,(1-A_rKn^{-r}) .\tag{2}
$$
*One may take $u_1=1$ and $F^1=1$. The number $s_0$ depends on the family and on the orbit.*

**⟨1⟩1.** (i) holds.

**Proof.** The sum of the cups is a symmetric standard cup of $u$. $S$ bends the four legs with the cups of the summands, so it preserves $\operatorname{End}(u_0u_0)$ and $\operatorname{End}(u_1u_1)$ and acts there as the quarter turns of $u_0$ and $u_1$. By VR0 ⟨1⟩4, $S$ exchanges $1$ and $RR^*$. Sums of positive elements are positive.

**⟨1⟩2.** At $s=0$ the positive spectrum of $T_{p,n}$, with multiplicities, is the union of those of $(1-t)^{2n}T_{p,n}(F_x)$ and $t^{2n}T_{p,n}(F^1)$.

**Proof.** Decompose $u^{2n}$ into words in $u_0,u_1$. The translates of $F_{x,t,0}$ preserve each word, also at the seam by A1 item 2. They vanish on words whose strands differ in the pair concerned. $A$ is nonzero only on words that agree in the pairs $(1,2),(3,4),\dots$, and $B$ only on words that agree in $(2,3),\dots,(2n,1)$. So $T_{p,n}$ is nonzero only on $u_0^{2n}$ and $u_1^{2n}$. Each layer has $n$ factors, which gives the scalars.

**⟨1⟩3.** At $s=0$ every member is summable.

> **⟨2⟩1.** The ends $t=0$ and $t=1$.
>
> **Proof.** By ⟨1⟩2 the data have the nonzero spectrum of $F_x$ and of $F^1$.
>
> **⟨2⟩2. QED.** Let $0<t<1$. Let $a,b$ denote the two summands in ⟨1⟩2 with their scalars. A scalar $c^{2n}$ adds $2\log c$ to $f$ and does not change $\kappa_n$ or $W(n,n)$ of the summand. By ⟨1⟩2 $\Lambda_n=\max(\Lambda_n^a,\Lambda_n^b)$, so $f=\max(f_a,f_b)$. If $\Lambda_n=\Lambda_n^a$, then $\kappa_n=n(\Lambda^a_n-fn)\le\kappa^a_n$, and the same holds for $b$. So $\kappa_n\le\max(\kappa_n^a,\kappa_n^b)\to0$. Also $W(n,n)\le W^a(n,n)+W^b(n,n)$, which is bounded in $n$ by HF4(i). Hence HF4(i)(c) holds for the sum.

**⟨1⟩4.** There is $s_0$ as in (ii).

**Proof.** At $s=0$ the transfers do not vanish by ⟨1⟩2. For $s>0$, $T_{p,n}\ge s^{2n}$, and $K_{1,n}\ne0$ because $1\subset uu$. So the transfers are continuous data (F) on the compact space $X\times[0,1]\times[0,1]$, on spaces that do not depend on the point. The summable set is open by HF5(i) and contains $X\times[0,1]\times\{0\}$ by ⟨1⟩3. As $X\times[0,1]$ is compact, the tube lemma gives $s_0>0$ with $X\times[0,1]\times[0,s_0]$ in the summable set.

**⟨1⟩5. QED.** Apply HF5(ii) on the compact space $X\times[0,1]\times[0,s_0]$. This gives the common heat bound, $A_r$ and the limit of $\alpha_n(K)$. The computation in HF6 ⟨1⟩1 uses no hypothesis on $Q_n$ and gives $Q_n(Kn)\ge\mathcal De^{-K\kappa_n}\ge\mathcal D(1-K\kappa_n)$, which is (2). For $u_1=1$, $F^1=1$, $T_{p,n}$ is the identity of $\operatorname{Hom}(Fp,1)$, so $\kappa_n=0$ and the heat is constant.

**Consequence.** Here *summable* means summable on the chosen orbit $\mathcal N$. By (i) the map $(x,t)\mapsto F_{x,t,s}$ factors through the cone of $X$. So a map $x\mapsto F_x$ of a sphere into the summable faces on $u_0$, regarded as the map $x\mapsto F_x\oplus0$ into the faces on $u_0\oplus1$, extends to a map of the ball into the summable faces on $u_0\oplus1$. For $0<s\le s_0$ the shifted map $x\mapsto F_x\oplus0+s(1+RR^*)$ extends to a map of the ball into the summable positive definite faces on $u_0\oplus1$. So after this enlargement the homotopy class of such a map does not force a non-summable member. Nothing follows for the topology of the summable faces on $u_0$ itself.

## 4. PW6. A path of positive definite faces through coexistence

**Output PW6.** *Let $\mathcal C$ be nontrivial, $w$ as in VR2(ii) and $u=1_0\oplus1_1\oplus w$, with two copies of the unit. Let $F^c$ be the projection of $uu$ onto $1_c\otimes1_c$ and*
$$
 F_{t,s}=(1-t)F^0+tF^1+s(1+RR^*),\qquad t\in[0,1],\ s\ge0 .\tag{3}
$$
*Fix $\mathcal N$. There is $s_0>0$ such that the following hold for all $t\in[0,1]$ and $s\in[0,s_0]$.*

*(i) All conclusions of PW5 hold for this family. For $0<\eta\le s_0$ and $R_0\ge1+\eta(1+d_u)$ the path $t\mapsto F_{t,\eta}$ lies in the set $\mathcal X_u(\eta,R_0)$ of HF7.1.*

*(ii) The ends $t=0,1$ have $\varepsilon_n\to0$ and the limit vector $v^0$.*

*(iii) The member $t=\frac12$ has the limit vector $2v^0$. So $\varepsilon_n>\varepsilon_0$ at **every** $n\in2\mathcal N$.*

*(iv) At $s=0$ and $t=\frac12$, $q_n(m)=2$ for all $n\in\mathcal N$, $m>0$. For every $a>2$ there is $s_a\in(0,s_0]$ with $\sup_{n\in\mathcal N}q_n(Kn)\le a$ at $t=\frac12$ for all $s\in[0,s_a]$ and all dyadic $K\ge2$.*

*(v) After decreasing $s_0$ there are $c>0$ and $n_1$ with $\ell_p(n)\ge cn$ for all even $n\ge n_1$, all $(t,s)\in[0,1]\times[0,s_0]$ and all $p$ with $v^0_p=0$. This includes every $p$ with $\theta_p\ne1$.*

*(vi) At $s=0$ let $P$ project the first strand to $1_0$. For every $n\in\mathcal N$ and every $c\in(0,1)$ there is $t\in(0,1)$ with $\operatorname{Tr}(PT_{1,n}^n)=c\operatorname{Tr}T_{1,n}^n$.*

**⟨1⟩1.** (i) holds, and at $s=0$
$$
 T_{p,n}=(1-t)^{2n}P^0_{p,n}+t^{2n}P^1_{p,n},\qquad Z_p(n,m)=\big((1-t)^{2nm}+t^{2nm}\big)v^0_p,\tag{4}
$$
*where $P^c_{p,n}$ are orthogonal projections of rank $v^0_p$ with orthogonal ranges $\operatorname{Hom}(Fp,1_c^{2n})$.*

**Proof.** This is PW5 with $X$ a point, $u_0=1_0\oplus w$, $F_x=F^0$, $u_1=1_1$ and $F^1=1$. By VR2(ii) $F^0$ is summable with record $v^0$. (4) is PW5 ⟨1⟩2 with VR2(ii). Moreover $\eta\le F_{t,\eta}\le1+\eta(1+d_u)$, because $\lVert RR^*\rVert=R^*R=d_u$. The strand $u=1_0\oplus(1_1\oplus w)$ is of the kind in HF7.1, since $uu$ contains $(1\oplus w)^{\otimes2}$ and generates.

**⟨1⟩2.** (ii) holds after decreasing $s_0$.

**Proof.** By (4) $\varepsilon_{2\nu}=0$ at $s=0$, $t\in\{0,1\}$. By VR3.1(iii) $\varepsilon_{2\nu}<\varepsilon_0$ for small $s$, with the same limit vector on the connected segment. VR3 gives $\varepsilon_n\to0$.

**⟨1⟩3.** *The exchange symmetry.* Let $\mathcal V=\mathrm{Vec}_{\mathbb Z/2}$ with simple objects $1,g$, let $\mathsf A=1\oplus g$, $\mathcal C'=\mathcal C\boxtimes\mathcal V$ and let $\Omega:\mathcal C'\to\mathcal C$ forget the grading. There are a strand $u'=(1\boxtimes\mathsf A)\oplus(w\boxtimes1)$ in $\mathcal C'$ and faces $F'_s$ on it with $\Omega(u')=u$, $\Omega(F'_s)=F_{1/2,s}$, and $u'u'$ generates $\mathcal C'$.

> **⟨2⟩1.** The strand.
>
> **Proof.** Let $e_0,e_1$ be the isometries $1_c\to1_0\oplus1_1=\mathbb C^2$. The exchange $\chi:e_0\leftrightarrow e_1$ has the eigenvectors $e_\pm=(e_0\pm e_1)/\sqrt2$. Grade $\mathbb C^2$ by the eigenvalues of $\chi$, so that $\mathbb C^2=\Omega(\mathsf A)$ with $e_+$ in degree $1$ and $e_-$ in degree $g$. The cup $e_0\otimes e_0+e_1\otimes e_1=e_+\otimes e_++e_-\otimes e_-$ is even. It is the symmetric standard cup of $\mathsf A$, with norm squared $2=d_{\mathsf A}$. Add the cup of $w$.
>
> **⟨2⟩2.** The faces.
>
> **Proof.** Put $\chi_u=\chi\oplus1_w$, the grading operator of $u=\Omega(u')$. The image of $\Omega$ on $\operatorname{End}(u'u')$ consists of the $G\in\operatorname{End}(uu)$ that commute with $\chi_u\otimes\chi_u$. This holds for $F^0+F^1$ and $1$, and for $RR^*$ since $(\chi_u\otimes\chi_u)R=R$. $\Omega$ is a faithful $*$-functor, so $F'_s\ge0$. It preserves the tensor product and the cups, so it commutes with $S$, and $S(F'_s)=F'_s$ by faithfulness.
>
> **⟨2⟩3. QED.** $u'u'$ contains $1$, $1\boxtimes g$ and $w\boxtimes1$. As $w$ generates $\mathcal C$, these generate $\mathcal C'$.

**⟨1⟩4.** *The seam.* Let $\mathbf m\in\operatorname{Irr}Z(\mathcal V)$ be $g$ with the half-braiding $g\otimes V\to V\otimes g$ given by the flip of vector spaces. Then $p\boxtimes1$ and $p\boxtimes\mathbf m$ are simple in $Z(\mathcal C')$, and unitarily, for all $p$, even $n\ge4$ and $s$,
$$
 T_{p,n}(F_{1/2,s})\cong T_{p\boxtimes1,n}(F'_s)\oplus T_{p\boxtimes\mathbf m,n}(F'_s).\tag{5}
$$

> **⟨2⟩1.** For an object $Y$ of $\mathcal C'$, $\Omega$ identifies $\operatorname{Hom}_{\mathcal C}(Fp,\Omega Y)$ with the orthogonal sum of $\operatorname{Hom}_{\mathcal C'}(Fp\boxtimes1,Y)$ and $\operatorname{Hom}_{\mathcal C'}(Fp\boxtimes g,Y)$, isometrically for the trace inner products.
>
> **Proof.** Let $\chi_Y$ be the grading operator of $\Omega Y$, $+1$ in degree $1$ and $-1$ in degree $g$. Postcomposition with $\chi_Y$ is a self-adjoint unitary whose eigenspaces are the two images. The trace on $Fp\boxtimes h$, $h\in\{1,g\}$, is that on $Fp$ since $d_h=1$.
>
> **⟨2⟩2.** The identification takes the bend $L_{u'}$ of A1 in the puncture $p\boxtimes1$ and in the puncture $p\boxtimes\mathbf m$ to the bend $L_u$ in the puncture $p$.
>
> **Proof.** The bend is made of the cup, the cap and the half-braiding. $\Omega$ preserves cups and caps. The half-braiding of $p\boxtimes1$ with $i\boxtimes V$ is that of $p$ with $i$, tensored with the identity of $V$. For $p\boxtimes\mathbf m$ it is that of $p$ with $i$ tensored with the flip $g\otimes V\to V\otimes g$, which becomes the identity of $V$ after the underlying line of $g$ is identified with $\mathbb C$. In both cases $\Omega$ gives the half-braiding of $p$ with $\Omega(i\boxtimes V)=i\otimes V$.
>
> **⟨2⟩3. QED.** Off the seam the translates of $F'_s$ and of $F_{1/2,s}$ act by postcomposition and correspond under $\Omega$. The translate across the seam is the conjugate of a translate off the seam by a bend, and corresponds by ⟨2⟩2. So $A$, $B$ and $A^{1/2}BA^{1/2}$ correspond.

**⟨1⟩5.** The transfers of $F'_s$ are data (F) for $\mathcal C'$ on the even sizes from four on. They have the same $\lambda_n$ as $F_{1/2,s}$. At $s=0$ the normalised traces in $p\boxtimes1$ and in $p\boxtimes\mathbf m$ equal $v^0_p$ at all sizes and times.

> **⟨2⟩1.** The last claim holds with $2^{-2n}$ in the place of $\lambda_n$.
>
> **Proof.** By (4), $T_{p,n}(F_{1/2,0})=2^{-2n}(P^0+P^1)$, with range $\operatorname{Hom}(Fp,1_0^{2n})\oplus\operatorname{Hom}(Fp,1_1^{2n})$. The grading operator exchanges the two words $1_0^{2n}$, $1_1^{2n}$. So its even and its odd part in the range both have dimension $v^0_p$. By (5) and ⟨1⟩4 ⟨2⟩1 they are the ranges in the two punctures.
>
> **⟨2⟩2.** The transfers of $F'_s$ do not vanish, and the norms agree.
>
> **Proof.** For $s=0$ use ⟨2⟩1 at $p=1$. For $s>0$, $F'_s\ge s$ and $1\subset u'u'$. So VR0(iv) gives data (F) for $\mathcal C'$. By VR0(ii) for $\mathcal C'$ the joint norm $\lambda'_n$ is attained in the puncture $1\boxtimes1$, and by VR0(ii) for $\mathcal C$ the joint norm $\lambda_n$ is attained at $p=1$. By (5) at $p=1$, $\lambda_n=\max(\lVert T_{1\boxtimes1,n}\rVert,\lVert T_{1\boxtimes\mathbf m,n}\rVert)=\lambda'_n$.
>
> **⟨2⟩3. QED.** By ⟨2⟩2, $\lambda_n=2^{-2n}$ at $s=0$.

**⟨1⟩6.** (iii) holds after decreasing $s_0$.

**Proof.** Let $\varepsilon'_n$ denote the number $\varepsilon_n$ for $F'_s$ and $\mathcal C'$. By ⟨1⟩5 at $p=1$, $1+\varepsilon'_{2\nu}=v^0_1=1$ at $s=0$. The category $\mathcal C'$ has more than one simple object. By VR3.1(iii) for $\mathcal C'$, with **its** constant $\varepsilon_0(\mathcal C')$, there is $s_1>0$ with $\varepsilon'_{2\nu}<\varepsilon_0(\mathcal C')$ on $[0,s_1]$ and the limit vector there is that of $s=0$. Its entries at $p\boxtimes1$ and $p\boxtimes\mathbf m$ are $v^0_p$. Take $s_0\le s_1$. By (5) and the equality of norms $\lambda_n^{-n}Z_p(n,n)\to2v^0_p$ for $F_{1/2,s}$. This member is summable by (i), so its limit vector is $2v^0$. Now $v_1=2$, and PW4(i) for $\mathcal C$ gives the claim.

**⟨1⟩7.** (iv) holds.

**Proof.** The first claim is (4) at $p=1$, $t=\frac12$, where $\lambda_n=2^{-2n}$. For the second, $q_n(Kn)\le q_n(n)=W(n,n)e^{-\kappa_n}\le e^{w_n}\le\exp\big(w_\nu+2\sum_{k\ge0}\kappa_{\nu2^k}\big)$ by HF1(3). At $s=0$, $\kappa_n=0$ and $w_\nu=\log2$. As $s\downarrow0$, $w_\nu$ and each $\kappa_{\nu2^k}$ are continuous by HF5(i), and $\kappa_{\nu2^k}\le A_1\nu^{-1}2^{-k}$ on $[0,s_0]$ by (i). So the right side tends to $2$ by dominated convergence. It does not depend on $n$ or $K$.

**⟨1⟩8.** (v) holds.

> **⟨2⟩1.** After decreasing $s_0$ there is $E_1<\infty$ with $\varepsilon_m\le E_1$ for all $m\in4\mathbb N$, $m\ge8$, and all $(t,s)\in[0,1]\times[0,s_0]$.
>
> **Proof.** Apply (i) also on the orbit $\{4\cdot2^k\}$, with its own $s_0$, and take the smaller one. This bounds $\varepsilon_{2^k}$ for $k\ge3$ by one number. PR160 P.1 with $\nu=4$ carries it to all $m\in4\mathbb N$, $m\ge16$. The size $12$ is covered by continuity on a compact set.
>
> **⟨2⟩2.** $v^0_p=0$ if $\theta_p\ne1$.
>
> **Proof.** Let $h\in\operatorname{Hom}(Fp,1)$. In A1 take $X=1$. The bend along the unit strand is the identity, and item 4 gives $h=L_1h=h\,\theta_p^{-1}$.
>
> **⟨2⟩3. QED.** Let $L_0,c_1,n_0(2)$ be the constants of T1 for $\mathcal C,E_1$, and $r=\max(4,n_0(2))$. Let $v^0_p=0$. By (4) $T_{p,n}=0$ and $\ell_p(n)=\infty$ at $s=0$, for all $t$ and $n$. The functions $\ell_p(n)$ are continuous in $(t,s)$ with values in $[0,\infty]$. Only finitely many $p$ and finitely many even $n\in[r,2r]$ are involved, and $[0,1]$ is compact. So for all $t$ and all small $s$, $\ell_p(n)\ge L_0$ for these $p$ and $n$. Decrease $s_0$ accordingly. T1 with $q=2$ and $H=\infty$ gives $\ell_p(n)\ge c_1n/r$ for all even $n\ge r$. Put $c=c_1/r$ and $n_1=r$.

**⟨1⟩9. QED.** For (vi), $P$ commutes with $T_{1,n}$ at $s=0$ and is one on the range of $P^0$ and zero on that of $P^1$. By (4) the ratio is $(1-t)^{2n^2}/\big((1-t)^{2n^2}+t^{2n^2}\big)$. It is continuous in $t$ and runs from $1$ to $0$. The numbered steps give (i)–(vi) with the least of the finitely many values of $s_0$.

## 5. What PW5 and PW6 exclude, and what they do not

- **The margin in PW4(iii).** The constant witness $t=\frac12$, $s=0$ satisfies all hypotheses of PW4(iii) except that $q_m(Km)=2$. It has no floor. So $2-\delta$ cannot be replaced by $2$ for faces. By PW6(iv) it cannot be replaced by any number above $2$ for positive definite faces. This holds for every $\mathcal C$. A heat level $E<1$ would also exclude $v_1\ge2$. It would exclude every fixed limit record with $\kappa\ge\frac23\log2$ too, because $\kappa=\frac23\gamma$ there by [VR4(iii)](../vacuum-return/limits.md#1-the-set-of-limits) and $1+\varepsilon\ge e^\gamma$.
- **Joining two faces.** Let an argument use only the two ends of a path, or the homotopy class of a compact family, and permit the enlargement $u_0\oplus u_1$ of PW5. Then it cannot yield a member that is non-summable on the chosen orbit. The ends $F_x\oplus0$ and $0\oplus F^1$ in PW5 may have different limit vectors.
- **Tuning a marked ratio.** By PW6(vi) a marked ratio can take any prescribed value in $(0,1)$ at each size, at summable members.
- **Light charges of nontrivial twist.** The path of PW6 joins members with the vectors $v^0$ and $2v^0$ with one heat bound, and confines every charge with $\theta_p\ne1$ uniformly. So a change of the limit vector and a heat bound alone do not force a light charge of nontrivial twist. [T5](../charged-windows/light.md#5-t4-and-t5-what-the-twist-sees) assumes in addition a common gap in the unit puncture, and its vectors have first entry $1$. The midpoint has $v_1=2$, and for $s>0$ its scaled unit gap tends to zero along the orbit by Argument C of the [review](../../reviews/reconstruction/prefix-witness/review-sol.md). Both ends of the path have the vector $v^0$. PW6 does not decide whether the common gap in T5 can be weakened for a family that joins two different vectors with first entry $1$.
- **The certificate of PW1.** By (2) the inequality $Q_n(Kn)\le2-\delta$ fails at all late sizes on the whole path, also for $K$ up to any fixed power of $n$.

**Not excluded.** A member with a floor on a given strand, in particular in $\mathcal X_u(\eta,R_0)$. The set of all faces on one fixed strand is not a cone of the kind in PW5. Nor is an argument excluded that uses the fusion of $u$, a property of a specific family, or a charge.
