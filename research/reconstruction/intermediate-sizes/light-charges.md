# Do light charges and a simple unit vacuum exclude a charged vacuum?

*23 December 2026. PR160, second part, by GPT-6.3 Astra with additions by Claude Opus 5.6. [Guide and scope](README.md) · [Intermediate sizes](progression.md) · [Sources and changes](../../reviews/reconstruction/intermediate-sizes/provenance.md)*

**Question J.** Let a turned positive transfer have bounded heat, a simple top in the unit puncture and a uniform scaled gap **within that puncture**. Suppose the lowest scaled level of every charge stays bounded. Is it impossible for a nonunit level to tend to zero along a subsequence?

**Answer.** This cannot be used to prove the joint vacuum for local faces $F\ge0$ with $S(F)=F$. Suppose one such face passes the [PR151 tests](../vacuum-return/README.md#the-remaining-obstruction) on a doubling orbit. Then a second face, built from it for the same category and still literally fixed by the quarter turn, has all the stated properties and a charged ground state at every late size **of that orbit** (J3(i)). On all late even sizes there is an example if the first face also has there a simple unit top and a uniform unit gap, and the example may then be the first face itself (J3(ii)).

**What this is not.**

- It is a **conditional obstruction, relative to a supplied passing face**. No passing face is known for any category, and none is constructed.
- The second face is a direct sum with a kernel. It is positive semidefinite and never positive definite. The question for $F>0$ is open.
- It is no counterexample to PR151. The second face fails the joint test of [VR5](../vacuum-return/limits.md#2-the-joint-test), as it must, and the PR151 conjecture asks only that *some* face passes.

**Mechanism.** Read the original transfer on closed paths of regular heights. A fourth root of dimensions makes the height face fixed by the ordinary rotation and keeps every torus trace. Put two copies of it on a summand made of copies of the unit. The new top leads the old one by exactly $\kappa_n$ in scaled units. So every charge of the old component stays at a bounded positive level, while the neutral component supplies charged ground states. Operations on a proper arc cannot pass from one component to the other. The coexistence mechanism is that of [PR15](../coexistence.md#1-coexistence-with-one-critical-component). The added summand has no role except in this argument.

## 1. An ordinary face from regular heights

**Named inputs.**

- $\mathcal C$ is a unitary fusion category with simples $a,b,c,d$ of dimensions $d_a,d_b,d_c,d_d$. The simples of $Z(\mathcal C)$ are $p$, with underlying objects $Fp$. Put $v_p=\dim\operatorname{Hom}(1,Fp)$. Cups, conjugates and the seam are as in [A1 §§1–2](../../annulus-lattice.md#1-setting).
- $u$ is a nonzero symmetrically self-dual strand with cup $R:1\to uu$ for both orientations. The quarter turn is that of [PR155 §1](../finite-return-rank/README.md#1-complete-two-way-presentations),
$$
 S(F)=(R^*\otimes1_{uu})(1_u\otimes F\otimes1_u)(1_{uu}\otimes R).
$$
On a symmetric strand it is the inverse of the turn in [A24 §1](../../turned-strip.md#1-the-cut), and the two have the same fixed faces.
- $F\in\operatorname{End}(uu)$ with $F\ge0$ and $S(F)=F$, and its transfers $T_{p,n}$ of [PR151 VR0(iv)](../vacuum-return/closed.md#1-families-of-transfers), with $2n$ strands for $n$ cells.
- [L3 §2 items 1–3](../../tube-paths.md#2-results) for the identity seam, as in [PR7 §1](../height.md#1-a-finite-decomposition-including-the-product). The space $\bigoplus_a\operatorname{Hom}(a,au^{2n})$ with the spherical trace inner product is $\bigoplus_p\operatorname{Hom}(Fp,u^{2n})\otimes\mathbb C^{v_p}$. This intertwines word actions and cyclic recuts, hence all products of both matching layers.

**Definition.** Let $V_{ab}=\operatorname{Hom}(b,au)$ with $\alpha^*\beta=\langle\alpha,\beta\rangle1_b$, and $V=\bigoplus_{a,b}V_{ab}$. Write $\alpha:a\leadsto b$ for $\alpha\in V_{ab}$. For $\alpha:a\leadsto b$ and $\beta:b\leadsto c$ put $P_{\alpha\beta}=(\alpha\otimes1_u)\beta$. Define
$$
 \alpha^\natural=\sqrt{\frac{d_a}{d_b}}\,(\alpha^*\otimes1_u)(1_a\otimes R)\in V_{ba}.
$$
For $\delta:a\leadsto d$ and $\gamma:d\leadsto c$ let $W_F(\delta,\gamma;\alpha,\beta)1_c=P_{\delta\gamma}^*(1_a\otimes F)P_{\alpha\beta}$. Let $G$ be the operator on $V\otimes V$ with
$$
 \langle\delta\otimes\gamma,G(\alpha\otimes\beta)\rangle=\Big(\frac{d_ad_c}{d_bd_d}\Big)^{1/4}W_F(\delta,\gamma;\alpha,\beta)       \tag{1}
$$
on these paths, and zero on pairs that do not compose and between different outer endpoints.

**Output J1.** *The operation $\natural$ is an antiunitary involution of $V$. Let $S_V$ be the quarter turn for the symmetric cup $\sum_\alpha\alpha\otimes\alpha^\natural$ over an orthonormal edge basis. Then $G\ge0$ and $S_V(G)=G$. Let $T^G_n$ be the ordinary transfer on $V^{\otimes2n}$ built from both matching layers of $G$. For every even $n\ge4$ its nonzero spectrum with multiplicities is that of*
$$
 \bigoplus_pT_{p,n}\otimes1_{\mathbb C^{v_p}} .                                                                             \tag{2}
$$

**⟨1⟩1.** $\natural$ is an antiunitary involution, and
$$
 1_a\otimes R=\sum_{b,\ \alpha:a\leadsto b}\sqrt{d_b/d_a}\;P_{\alpha\,\alpha^\natural} .                                     \tag{3}
$$

**Proof.** By the trace identities (P) of A1 §1, the trace of $(\alpha^\natural)^*\beta^\natural$ is $\frac{d_a}{d_b}\operatorname{Tr}_{au}(\alpha\beta^*)=d_a\langle\beta,\alpha\rangle$, so by simplicity of $a$ it equals $\langle\beta,\alpha\rangle1_a$. Applying $\natural$ twice cancels the dimension ratios and leaves $\alpha$ by $(R^*\otimes1_u)(1_u\otimes R)=1_u$. The summand in (3) is $(\alpha\alpha^*\otimes1_u)(1_a\otimes R)$, and $\sum\alpha\alpha^*=1_{au}$. In a basis that is real for $\natural$ the cup on $V$ is the usual Hilbert space cup.

**⟨1⟩2.** $G\ge0$.

**Proof.** For fixed $a,c$ the $P_{\alpha\beta}$ over orthonormal edge bases form an orthonormal basis of $\operatorname{Hom}(c,auu)$. There $W_F$ is the matrix of postcomposition with $1_a\otimes F\ge0$. Multiply on both sides by the positive diagonal matrix with entry $(d_ad_c)^{1/8}d_b^{-1/4}$ on a path through $b$. This is (1). Extend by zero.

**⟨1⟩3.** For every $F\in\operatorname{End}(uu)$
$$
 W_{S(F)}(\gamma,\beta^\natural;\delta^\natural,\alpha)=\sqrt{\frac{d_ad_c}{d_bd_d}}\;W_F(\delta,\gamma;\alpha,\beta).           \tag{4}
$$

> **⟨2⟩1.** On paths of length four, $1_u\otimes F\otimes1_u$ keeps the first and the fourth edge and acts on the middle two by $W_F$ at their outer heights.
>
> **Proof.** Compose the four edge isometries as in $P_{\alpha\beta}$. The first pair collapses by orthogonality, the middle pair gives the scalar $W_F$, and the last pair gives its inner product. Different endpoints are orthogonal by simplicity.
>
> **⟨2⟩2. QED.**
>
> **Proof.** Start at $d$ with $\delta^\natural,\alpha$, ending at $b$. By (3), $1_{uu}\otimes R$ appends $\beta,\beta^\natural$ through $c$ with coefficient $\sqrt{d_c/d_b}$ for the specified last output. By ⟨2⟩1 the middle operation gives $W_F(\delta,\gamma;\alpha,\beta)$. Closing $\delta^\natural,\delta$ with the adjoint of (3) gives $\sqrt{d_a/d_d}$. The product is (4) for basis edges. Both sides are linear in $\alpha,\beta$ and antilinear in $\gamma,\delta$.

**⟨1⟩4.** $S_V(G)=G$.

**Proof.** The cup on $V$ has all coefficients one in dual edge bases. So the entry of $S_V(G)$ at output $\gamma\otimes\beta^\natural$ and input $\delta^\natural\otimes\alpha$ is the entry of $G$ on the right of (4). Composability and matching outer endpoints rotate to the same conditions on the new paths. Explicitly, the two equalities of adjacent heights and the two equalities of outer heights exchange roles under the reversals in (4). So zero entries turn to zero entries. On the turned path the ratio in (1) is inverted. Its inverse fourth root times the square root in (4) is the original fourth root. Use $S(F)=F$.

**⟨1⟩5.** On closed paths the two layers of $G$ are $DAD$ and $D^{-1}BD^{-1}$, where $A,B$ are the two layers of $F$ in the orthonormal path basis of $\bigoplus_a\operatorname{Hom}(a,au^{2n})$ and $D$ is a positive diagonal matrix.

> **⟨2⟩1.** Every power trace of $T^G_n$ at an integer exponent at least one is the trace of the same power of the product of the two layers on closed paths.
>
> **Proof.** Cyclicity removes the outer square roots. A mismatch between the end of one edge and the start of the next is killed by the matching that contains the pair, and the other matching preserves both heights. So a full period kills every path with a mismatch, and both layers preserve the closed paths.
>
> **⟨2⟩2.** For $G$ and for the unweighted path matrices $A,B$ of $F$ the claim holds with
> $$
>  D(h)=\prod_{i\ {\rm even}}d_{h_i}^{1/4}\prod_{i\ {\rm odd}}d_{h_i}^{-1/4}\qquad(h_0,\dots,h_{2n}=h_0,\ 0\le i<2n).
> $$
>
> **Proof.** In the first matching each even height is an outer endpoint of two pairs and is held fixed, and each odd height is one middle height. The diagonal factors of ⟨1⟩2 multiply to $D$ on each side. In the second matching the roles are exchanged, also at the seam.
>
> **⟨2⟩3. QED.**
>
> **Proof.** Divide the closed path vector in $\operatorname{Hom}(h_0,h_0u^{2n})$ by $\sqrt{d_{h_0}}$. By (P) this is an orthonormal basis, and off the seam the path matrix is $W_F$. In L3 §2 item 3 the factor $\sqrt{d_{h_0}/d_{h_1}}$ converts this normalisation to the one after the cyclic shift. So the recut permutes basis vectors, and $A,B$ are the two layers in the stated identification.

**⟨1⟩6. QED.**

**Proof.** In every integer power trace the factors $D$ and $D^{-1}$ of ⟨1⟩5 cancel. Apply L3 §2 items 1–3. So $T^G_n$ and (2) have the same power traces at all positive integers. Positive matrices of finite rank with equal power traces have the same positive eigenvalues with multiplicities, successively from the top. Add ⟨1⟩1, ⟨1⟩2 and ⟨1⟩4.

The kernels in J1 may differ. The turn of $G$ is an equality of operators, without a residual gauge.

## 2. Two components with a controlled relative energy

**Named inputs.** Those of §1 with $\mathcal D>1$, with $u^2$ generating and containing $1$, and with nonzero transfers at all even $n\ge4$. By [U0](progression.md#3-nonvanishing-at-every-size) one even size suffices for the last condition. Let $\mathcal S$ be one doubling orbit of even sizes at least four, or the set of all even $n\ge4$. For the **supplied** face assume on $\mathcal S$:

- (Heat), that is $\sup_{n\in2\mathcal S}Q_n(n/2)<\infty$.
- A uniform joint gap. For some $\Delta>0$ and all late $n\in\mathcal S$ the top $\lambda_n$ of $T_n=\bigoplus_pT_{p,n}$ is simple, and every other positive eigenvalue is at most $\lambda_ne^{-\Delta/n}$.

Use the notation $\Lambda_n,Q_n,W_{p,n},a_n,\kappa_n,\ell_p$ and the constant $f=\lim_{n\in\mathcal S}\Lambda_n/n$ of [progression.md](progression.md#1-inputs-and-a-convex-bulk-term). By [VR2(ii)](../vacuum-return/closed.md#3-a-gap-in-kappa-and-what-closed-conditions-cannot-do), $v_1=1$ and $\sum_pd_pv_p=\mathcal D$.

**Construction.** Let $w$ be the sum of copies of $1$ with multiplicity space $V\otimes V$ and the cup of the antiunitary involution $\natural\otimes\natural$. On $ww$ let $G^{[2]}$ be $G\otimes G$, with the factors at each site reordered so that each copy of $G$ acts on its own two letters. Put
$$
 \widetilde u=u\oplus w,\qquad \widetilde F|_{uu}=F,\qquad \widetilde F|_{ww}=e^{-f/2}G^{[2]},\qquad \widetilde F|_{uw\,\oplus\,wu}=0,        \tag{5}
$$
with no off-diagonal terms and the direct-sum cup. The number $f$ is a limit over the sizes of the supplied family.

**Output J2.** *$\widetilde F$ is positive semidefinite with a nonzero kernel, and $S_{\widetilde u}(\widetilde F)=\widetilde F$. Its transfers are nonzero and satisfy (Heat) on $\mathcal S$. At late sizes they have a simple unit top with a uniform scaled gap within the unit puncture. There are $0<c\le M<\infty$ and $L<\infty$ with, for all late $n\in\mathcal S$,*
$$
 c\le\kappa_n\le M,\qquad
 \widetilde\ell_p(n)=\begin{cases}0,&v_p>0,\\ \kappa_n+\ell_p(n),&v_p=0,\end{cases}\qquad
 \max_p\widetilde\ell_p(n)\le M+L .                                                                                          \tag{6}
$$
*Some $p\ne1$ has $v_p>0$. So the answer to Question J is negative for $\widetilde F$ on $\mathcal S$.*

**⟨1⟩1.** There are $c,M,L$ with $c\le\kappa_n\le M$ and $\max_p\ell_p(n)\le L$ for the supplied transfer at all late $n\in\mathcal S$.

> **⟨2⟩1.** On every doubling orbit in $\mathcal S$ there are a dyadic $K\ge2$ and $\delta\in(0,1)$ with $Q_n(Kn)\le2-\delta$ at all late sizes.
>
> **Proof.** This is VR5, (c) implies (a), under (Heat).
>
> **⟨2⟩2. QED.**
>
> **Proof.** Take $\mathcal O=\mathcal S$ if $\mathcal S$ is an orbit, and any doubling orbit $\mathcal O\subset\mathcal S$ otherwise. By ⟨2⟩1, (H) and (V) of [Output P](progression.md#2-from-the-orbit-to-every-size) hold on $\mathcal O$, with $b=j_0=2$. Its parts 1–3 give the bounds at all late even sizes.

**⟨1⟩2.** $\widetilde F$ has the stated local properties and nonzero transfers. The positive spectrum in puncture $p$ is the union, with multiplicities, of that of $T_{p,n}$ and that of
$$
 e^{-fn}\,(T^G_n\otimes T^G_n)\otimes1_{\mathbb C^{v_p}} .                                                                  \tag{7}
$$

> **⟨2⟩1.** The local properties hold.
>
> **Proof.** Bending a term on $uu$ or on $ww$ keeps only the corresponding summand of each cup. On $w$ the two tensor factors bend separately, so J1 gives the invariance of $G^{[2]}$. Positivity is preserved by tensor products and direct sums. The summand $uw\oplus wu$ is nonzero and lies in the kernel. The strand $\widetilde u$ is symmetrically self-dual, and $\widetilde u^2\supset u^2$ generates and contains $1$.
>
> **⟨2⟩2.** Only the two homogeneous words, with all strands $u$ or all strands $w$, carry positive spectrum.
>
> **Proof.** Insert the projections onto $u$ and $w$ on every strand. Both layers are diagonal in these types and kill unequal neighbours in their matching. The types pass the seam by the transpose identity and naturality of the crossing in A1 §§1–2, as in [PR140.2 ⟨1⟩4](../gap-heat/README.md#3-doubling-the-strand). Each cyclic adjacency lies in one of the two matchings.
>
> **⟨2⟩3. QED.**
>
> **Proof.** The word of $u$ gives $T_{p,n}$, which is not zero for all $p$. On the word of $w$ every strand is a copy of the unit and its crossings are trivial. So the puncture contributes the factor $\operatorname{Hom}(Fp,1)$ of dimension $v_p$, and the two copies of $G$ act independently. One period has $2n$ faces, and $(e^{-f/2})^{2n}=e^{-fn}$.

**⟨1⟩3.** The new top is $\widetilde\lambda_n=e^{-fn}\lambda_n^2$ at late sizes, and its scaled distance to $\lambda_n$ is $\kappa_n$.

**Proof.** By J1, VR0(ii), $v_1=1$ and the joint gap, $T^G_n$ has the simple top $\lambda_n$, and its other positive eigenvalues are at most $\lambda_ne^{-\Delta/n}$. So the top of (7) is $e^{-fn}\lambda_n^2=\lambda_ne^{\kappa_n/n}$, for every $p$ with $v_p>0$. It exceeds $\lambda_n$ by ⟨1⟩1.

**⟨1⟩4.** (6) holds, some $p\ne1$ has $v_p>0$, and the scaled gap in the unit puncture is at least $\min(\Delta,c)$.

**Proof.** For $p=1$ the top of (7) is simple, its next level is at least $\Delta$, and the word of $u$ starts at level $\kappa_n\ge c$. If $v_p>0$ the word of $w$ gives level zero. If $v_p=0$ only the word of $u$ contributes, with levels raised by $\kappa_n$. Use ⟨1⟩1. The second claim is $\sum_pd_pv_p=\mathcal D>1=v_1$.

**⟨1⟩5. QED.**

**Proof.** For every $n\in\mathcal S$, B(i), J1 and $v_1=1$ give $\|T^G_n\|=\lambda_n$. By (7) the word of $w$ has the joint top $e^{-fn}\lambda_n^2$. This is at least $\lambda_n$, since $a_n\ge0$ by B(ii). So it is the joint top $\widetilde\lambda_n$ also at early sizes, where it need not be simple. By (2) and (7), for $t>0$
$$
 \widetilde Q_n(t)=e^{-t\kappa_n/n}Q_n(t)+\mathcal D\Big(\sum_pv_pW_{p,n}(t)\Big)^2\le Q_n(t)+\mathcal DQ_n(t)^2,                 \tag{8}
$$
since $v_p\le d_p$. Take $t=n/2$ on $2\mathcal S$. This is (Heat). The rest is ⟨1⟩2–4.

By (6) the joint ground weight of $\widetilde F$ at late sizes is $\sum_pd_pv_p=\mathcal D$. So $\widetilde Q_n(t)\ge\mathcal D\ge2$ for each late $n\in\mathcal S$ and every $t>0$, and VR5(a) fails.

**Output J3.** *Let $F$ satisfy the inputs of §1 for a category with $\mathcal D>1$, with $u^2$ generating and containing $1$, and let it pass the two estimates of the PR151 conjecture on one doubling orbit of even sizes at least four.*

*(i) On that orbit there is a face with a kernel that has all properties in J2.*

*(ii) Suppose in addition that at every late even size the unit top of $F$ is simple and the other unit levels are bounded below by one positive constant. Then Question J has a negative answer on all even sizes, for $F$ itself or for $\widetilde F$.*

**⟨1⟩1.** (i) holds.

**Proof.** VR5 and VR5.1 give (Heat) and the uniform joint gap on the orbit. Apply J2.

**⟨1⟩2.** $F$ has (Heat) and bounded $\max_p\ell_p(n)$ at all late even sizes.

**Proof.** U0 and parts 1 and 3 of Output P.

**⟨1⟩3. QED.**

**Proof.** Suppose the uniform joint gap fails on the even sizes. By the simple unit top, the unit gap and finiteness of the labels, one nonunit puncture has levels that tend to zero along a subsequence. With ⟨1⟩2 $F$ is the example. If the joint gap holds, apply J2 with $\mathcal S$ all even sizes.

In the first case of (ii) the example may be positive definite. In the second it has a kernel. So J3 decides nothing about a statement restricted to $F>0$. A joint gap between the orbit sizes is not among the hypotheses of (ii).

**Output R2.** *Fix a category with $\mathcal D>1$ and one doubling orbit $\mathcal S$ of even sizes at least four. Let $\mathfrak J$ be the set of faces $F\ge0$, $S(F)=F$, on **all** symmetrically self-dual strands $u$ with $u^2$ generating and containing $1$, that have nonzero transfers and on $\mathcal S$ have (Heat), an eventually simple unit top with a uniform unit gap, and $\limsup_n\max_p\ell_p(n)<\infty$. The statement "no member of $\mathfrak J$ has a nonunit level that tends to zero along a subsequence" holds if and only if $\mathfrak J=\varnothing$.*

**⟨1⟩1.** If $\mathfrak J=\varnothing$ the statement holds.

**Proof.** There is nothing to check.

**⟨1⟩2.** If $\mathfrak J\ne\varnothing$ it fails.

**Proof.** Let $F\in\mathfrak J$ and suppose no nonunit level tends to zero along a subsequence. There are finitely many labels, so the nonunit levels are bounded below by some $\Delta'>0$ at late sizes. With the unit gap this is a uniform joint gap with simple top. By J2, $\widetilde F\in\mathfrak J$, on the larger strand $\widetilde u$, and it has nonunit level zero.

**⟨1⟩3. QED.**

**Proof.** Steps 1 and 2. The same proof applies with $\mathcal S$ all even sizes, because J2 does.

So for faces $F\ge0$ the implication in Question J either has no instance or is false. It is no step towards the PR151 conjecture in this class. Which case holds is not known.

## 3. Which operations miss the light charges

**Named inputs.** The face $\widetilde F$ of J2. Local coupons as in [A70.1](../../charged-spectators.md#1-the-finite-family) and PR7 §1. A coupon acts on the word of a segment, and its central line crosses exterior strands by the half-braiding. Adjoints are included. $\Omega_n$ is the unit top at a late size $n$ of the set $\mathcal S$ of J2. All sizes below are late sizes of $\mathcal S$. The *old word* is the word with all strands $u$, in every puncture.

**Output J4.** *Let a coupon be supported on fewer than $2n$ strands. The projection of its output on $\Omega_n$ to the old word vanishes in every puncture. The same holds for products of coupons in one common proper arc, and for coupons with arbitrary proper supports separated by strictly positive powers of $\widetilde T_n$. There is $q\ne1$ with $\sup_n\widetilde\ell_q(n)<\infty$ over late $n$ such that every spectral projection of $\widetilde T_{q,n}$ to finite levels annihilates all these outputs.*

**⟨1⟩1.** The claim on the old word holds for one coupon and for products in a common proper arc.

**Proof.** By J2, $\Omega_n$ lies in the word of $w$. A strand outside the common support keeps its summand $w$ under every action, by naturality of the crossing at the inclusion of that summand.

**⟨1⟩2.** It holds with positive powers of $\widetilde T_n$ between different supports.

**Proof.** By J2 ⟨1⟩2 a positive power kills mixed words. By ⟨1⟩1 only the word of $w$ remains after a coupon and a positive power. Iterate.

**⟨1⟩3. QED.**

**Proof.** Some $q$ has $v_q=0$. Otherwise $\mathcal D=\sum_pd_pv_p\ge\sum_pd_p>\big(\sum_pd_p^2\big)^{1/2}=\mathcal D$. Since $v_1=1$, $q\ne1$. All positive spectrum in $q$ lies in the old word, and its bottom is bounded by J2. Kernel vectors have infinite level.

**A finite level need not be accessible.** The charge $q$ has a bounded lowest level at every late size, and none of the operations listed in J4 reaches it from the vacuum. Bounded levels are a statement on the spectrum and give no local preparation. The restriction on products is needed. Two coupons with complementary supports and no power of $\widetilde T_n$ between them can together change every strand, and J4 says nothing about them.

**Inputs of R3.** Let $u=\bigoplus_iu_i$ be a finite sum of symmetrically self-dual strands with the direct-sum cup, and $F=\bigoplus_iF_i$ with $F_i\in\operatorname{End}(u_iu_i)$, $F_i\ge0$, $S(F_i)=F_i$, zero on mixed pairs. Let $T_n$ be its transfer and $T^{(i)}_n$ that of $F_i$. On a set $\mathcal S$ of even sizes at least four let $T_n$ have at late sizes a simple unit top $\Omega_n$ with scaled unit gap $\Delta$. *Access with constants $B,L,\beta$ at $n$* means that for every $q$ a coupon on a fixed proper arc, of norm at most $B$, takes $\Omega_n$ to a vector whose component on the $q$ levels at most $L$ has norm at least $\beta$.

**Output R3.** *At each late $n\in\mathcal S$ there is one $i(n)$ such that*

*(i) every eigenvector of $T_n$ of level **strictly below** $\Delta$, in any puncture, lies in the word with all strands $u_{i(n)}$;*

*(ii) the component on the positive spectrum of any coupon on fewer than $2n$ strands applied to $\Omega_n$ lies in that word;*

*(iii) at this size $T^{(i(n))}_n$ has the top of $T_n$, unit gap at least $\Delta$, a normalised joint trace at every $t>0$ no larger than that of $T_n$, and access with the same $B,L,\beta$ if $T_n$ has it.*

*So if $T_n$ has access along $\mathcal S$ and a nonunit level that tends to zero along a subsequence, there are one fixed $i$ and a further subsequence on which $T^{(i)}_n$ has both.*

**⟨1⟩1.** The positive spectrum of $T_n$ is the union of those of the transfers $T^{(i)}_n$ of $F_i$ on homogeneous words, and $\Omega_n$ lies in one of these words. Call it $i(n)$.

**Proof.** Mixed words vanish as in J2 ⟨1⟩2 ⟨2⟩2. So $T_n$ is block diagonal, and its unit top is simple.

**⟨1⟩2.** (i) holds.

**Proof.** Let $\mu>0$ be an eigenvalue of $T^{(i)}_{p,n}$ of level below $\Delta$. A52.1 turns the diagram of $F_i$ without any generation hypothesis, so $\|T^{(i)}_{p,n}\|\le\|T^{(i)}_{1,n}\|$ by VR0 ⟨1⟩1–2. So the word $i$ has a unit level below $\Delta$. By the unit gap this is the top, and $i=i(n)$.

**⟨1⟩3.** (ii) holds.

**Proof.** An untouched strand keeps its type $i(n)$, as in J4 ⟨1⟩1, and mixed words carry no positive spectrum.

**⟨1⟩4.** (iii) holds.

**Proof.** By ⟨1⟩1 the top of $T^{(i(n))}_n$ is that of $T_n$, and its positive spectrum is part of that of $T_n$. This gives the gap and the trace bound. Compress each coupon by the inclusions of $u_{i(n)}$ on the arc, with the identity on the added central line. The norm does not grow. By (ii) and naturality at the seam the components at finite levels do not change.

**⟨1⟩5. QED.**

**Proof.** There are finitely many $i$, so $i(n)$ is constant on a further subsequence. There the light nonunit level is eventually below $\Delta$ and lies in the word $i$ by (i).

**Limits of R3.** It compares one size at a time and fixes the summand only on the selected subsequence. It does not show that one summand has the top at all late sizes or on a doubling orbit, and it does not show that $u_i^2$ generates. A bound on the normalised joint trace of $T_n$ passes to the summand with the same constant at those selected sizes where it was imposed, and nowhere else.

**The question with accessible charges, open.** Fix one proper arc whose complement has positive length, and suppose there is access for **every** $q$ with $B,L,\beta$ independent of the late size. Assume (Heat) and the uniform unit gap. Can a nonunit level still tend to zero along a subsequence? By J4 $\widetilde F$ violates the hypothesis for each $q$ with $v_q=0$. By R3 a counterexample that is a direct sum has a summand with a light nonunit level and the same access on a subsequence of sizes. That is weaker than a counterexample on the whole set of sizes. Nothing here shows that the hypothesis suffices.

## 4. Closed traces alone

The next output needs no passing face. It concerns trace-class records without a local origin and says nothing about faces.

**Named inputs.** [PR153.4](../rectangular-traces/integer.md#the-theorem-and-its-proof). For every category with $\mathcal D>1$ there is a record $Z_p(b)=e^{\kappa b}\operatorname{Tr}e^{-bD_p}$, $b>0$, with $\kappa>0$, $D_p\ge0$ on nonzero spaces with trace-class heat, a one-dimensional joint kernel in the unit puncture, a joint gap $g_0>0$ and $Z(b)=S\,Z(1/b)$. Here $S$ is $C$ or $C^{-1}$. It is symmetric by [A78.1](../../present-dimensions.md#1-the-change-of-trace-coordinates-and-double-crossings), last step of the proof. By VR2(ii), $Sv=v$ for $v=(v_p)$.

**Output R4.** *Put $z=\sum_pv_pZ_p$ and $\widetilde Z=Z+z^2v$. Then $\widetilde Z(b)=S\widetilde Z(1/b)$ for all $b>0$, and $\widetilde Z_p(b)=e^{2\kappa b}\operatorname{Tr}e^{-b\widetilde D_p}$ with $\widetilde D_p\ge0$ of trace-class heat. The unit ground is simple with gap at least $\min(\kappa,g_0)$, every puncture has a finite lowest level, and $\dim\ker\widetilde D_p=v_p$. In particular the joint ground is charged.*

**⟨1⟩1.** The turn holds.

**Proof.** $z(b)=v^{\mathsf T}SZ(1/b)=(Sv)^{\mathsf T}Z(1/b)=z(1/b)$. So $S\widetilde Z(1/b)=Z(b)+z(b)^2v$.

**⟨1⟩2.** With $D^\natural=\bigoplus_qD_q\otimes1_{\mathbb C^{v_q}}$ the stated form holds for
$$
 \widetilde D_p=(D_p+\kappa)\oplus\big(D^\natural\otimes1+1\otimes D^\natural\big)\otimes1_{\mathbb C^{v_p}} .
$$

**Proof.** $z(b)=e^{\kappa b}\operatorname{Tr}e^{-bD^\natural}$. Expand $Z_p+z^2v_p$.

**⟨1⟩3. QED.**

**Proof.** $v_1=1$ and the joint kernel of $D$ lies in the unit puncture, so $\ker D^\natural$ is one-dimensional and $\dim\ker\widetilde D_p=v_p$. In the unit puncture the other levels are at least $\min(\kappa,g_0)$. Each $D_p$ acts on a nonzero space. Finally $\sum_pd_pv_p=\mathcal D>1$.

The operators $e^{(2\kappa-\widetilde D_p)/n}$ have the exact turn at all integer pairs of sizes and constant normalised heat. They fail (F) only because their spaces are infinite dimensional. J2 is the local form of $Z+z^2v$ when $Z$ comes from a supplied passing face. So a positive answer to Question J would have to use the finite local origin.
