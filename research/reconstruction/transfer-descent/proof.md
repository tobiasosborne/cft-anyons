# Why do passing rules on the factors of the centre give one on the input category?

*23 December 2026. PR163, outputs PR163.0–PR163.5, by Claude Opus 5.6. PR163.0 is by GPT-6.2 Sol, from its review. [Guide, scope and status](README.md)*

## 1. Rules, tests and imports

**Category.** $\mathcal C$ is a unitary fusion category with the conventions of [A1 §1](../../annulus-lattice.md#1-setting), and $\mathcal D_{\mathcal C}=\sum_{i\in\operatorname{Irr}\mathcal C}d_i^2$. It is *nontrivial* if $\mathcal D_{\mathcal C}>1$, hence $\mathcal D_{\mathcal C}\ge2$. $Z(\mathcal C)$ is the unitary centre and $\mathsf F:Z(\mathcal C)\to\mathcal C$ the forgetful functor. For simple $p\in Z(\mathcal C)$ with half-braiding $e^p$ put $K_p(X)=\operatorname{Hom}(\mathsf Fp,X)$ with the trace metric.

**Rule.** A *rule* on a nontrivial $\mathcal C$ is a pair $(u,G)$ as in [VR0(iv)](../vacuum-return/closed.md#1-families-of-transfers). The strand $u$ is symmetrically self-dual, with one standard cup $R:1\to uu$ for both orientations. $uu$ contains $1$ and generates $\mathcal C$. $G\in\operatorname{End}(uu)$ satisfies $G\ge0$ and $S(G)=G$, where $S$ is the quarter turn.

**Ring.** Take $2n$ strands $u$, $n\ge2$. *Cell* $c$ consists of the strands $2c-1,2c$. For $B\in\operatorname{End}(u^l)$, $l\le2n$, and $j\ge1$ put on $K_p(u^{2n})$
$$
 B_{[j]}=L_{u^{j-1}}^{-1}\,(B\otimes1)\,L_{u^{j-1}},                                                               \tag{1}
$$
with the move $L$ of A1. This is $B$ on the strands $j,\dots,j+l-1$ modulo $2n$. Let $A_n$ and $B_n$ be the products of $G_{[g]}$ over odd and even $g\in\mathbb Z/2n$, and
$$
 T_{p,n}=A_n^{1/2}B_nA_n^{1/2},\quad T_n=\bigoplus_pT_{p,n},\quad Z_p(n,m)=\operatorname{Tr}T_{p,n}^m,\quad\lambda_n=\lVert T_n\rVert=e^{\Lambda_n},\quad Q_n(m)=\lambda_n^{-m}\sum_pd_pZ_p(n,m).
$$

**Tests.** Let $\mathcal N=\{\nu2^k:k\ge0\}$ with $\nu\ge4$ even and $T_n\ne0$ on $\mathcal N$. With $1+\varepsilon_n=\lambda_n^{-n/2}Z_1(n/2,n)$ for $n\in2\mathcal N$,

- **(G)** $\limsup_{n\in\mathcal N}Q_n(Kn)<2$ for some $K=2^J$, $J\ge1$,
- **(H)** $\sup_{n\in2\mathcal N}\varepsilon_n<\infty$.

A rule *passes* on $\mathcal N$ if (G) and (H) hold. $\mathrm P(\mathcal C)$ means that some rule on $\mathcal C$ passes on some such orbit. When $f=\lim_{n\in\mathcal N}\Lambda_n/n$ is finite put $\kappa_n=n(\Lambda_n-fn)$. The formulas for $Q_n$ and $\varepsilon_n$ are also used at other sizes $n$ with $T_n\ne0$, with $n\ge4$ even for $\varepsilon_n$.

| Import | Statement used |
|---|---|
| [A1.1–A1.4](../../annulus-lattice.md#2-results) | $L_X$ is unitary, $L_X(S\otimes T)f=(T\otimes S)L_Xf$, $L_{X'}L_X=L_{XX'}$, and a full turn is a right multiplication by a unitary scalar of $\mathsf Fp$ |
| [L6 items 2–5](../../tube-product.md#2-results) | Tube brackets, product and adjoint. The tube modules at different simple punctures are irreducible and inequivalent when nonzero |
| [PR54.1](../dominant-descent.md#1-restricting-the-tube-matrices), [PR54.2](../dominant-descent.md#2-arbitrary-target-measurements) | Restriction of tube modules along a dominant unitary tensor functor, the isometry $\iota_n$ of unit spaces and the expectation $E_l$ |
| [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace) | The two readings of an arbitrary labelled torus diagram differ by one matrix $C$ that depends only on the category |
| [VR0 (1), ⟨1⟩1–2 and ⟨1⟩4](../vacuum-return/closed.md#1-families-of-transfers), [PR10 T-A ⟨1⟩2](../pressure.md#1-bonds-measurements-and-the-spatial-transfer) | The entries of $C$, data (F) and the checkerboard. Used only in PR163.0 |
| [VR2(ii)](../vacuum-return/closed.md#3-a-gap-in-kappa-and-what-closed-conditions-cannot-do), [VR3(i)](../vacuum-return/doubling.md#1-the-inequality) | $\sum_yd_y\dim\operatorname{Hom}(\mathsf Fy,1)=\mathcal D_{\mathcal C}$. $\varepsilon_n\ge0$ for data (F) |
| [VR5, VR5.1](../vacuum-return/limits.md#2-the-joint-test) | Comparison of (G), (H) with the PR151 conjecture |
| [PR86.1 ⟨1⟩1](../ty-transfer.md#1-conventions-and-products) | Punctures, rings and word algebras of an exterior product factor, for arbitrary factors |
| [Müger, math/0111205](https://arxiv.org/pdf/math/0111205), Theorem 4.14, p. 28, Theorem 6.4, p. 44, Theorem 7.10, p. 48 | $\dim Z(\mathcal C)=\mathcal D_{\mathcal C}^2$. The unitary centre is equivalent to the full centre and modular. For modular $\mathcal Z$, $Z(\mathcal Z)$ is the product of $\mathcal Z$ and its reverse |
| [Müger, math/0201017](https://arxiv.org/pdf/math/0201017), Definition 4.4, Theorem 4.5 and Remark 4.6, p. 12 | Prime modular categories. Every modular category is a finite product of them. The factorisation need not be unique |
| [Etingof–Gelaki–Nikshych–Ostrik](https://math.mit.edu/~etingof/egnobookfinal.pdf), Corollary 7.13.11, p. 163 | $\mathsf F$ is surjective, so dominant in the semisimple case |

**Marks and overlap.** A *mark* is an element of $\operatorname{End}(u^{2s})$ placed on $s<n$ consecutive whole cells. It is neutral, meaning that it preserves every puncture. At a size where $\lambda_n$ is a simple eigenvalue of $T_n$ let $\Omega_n\in K_1(u^{2n})$ be a unit top vector. Put
$$
 \langle B_1;m;B_2\rangle_n=\lambda_n^{-m}\langle\Omega_n,B_1T_{1,n}^mB_2\Omega_n\rangle,\qquad
 \operatorname{ov}_n(B)=\frac{|\langle\Omega_n,B\Omega_n\rangle|^2}{\lVert B\Omega_n\rVert^2}\quad(B\Omega_n\ne0).
$$
The vector $\Omega_n$ exists by PR163.0. The second number is the *vacuum overlap* of $B$. It is defined only if $B\Omega_n\ne0$. By (G) the top is simple at all late sizes of $\mathcal N$.

### The turn at every size

**Inputs.** A rule $(u,G)$ on a nontrivial $\mathcal C$, the ring above for every integer $n\ge2$, and the matrix $C$ of A52.1 with the entries VR0 (1). No transfer is assumed to be nonzero.

**Output PR163.0** (GPT-6.2 Sol). *For all integers $n,m\ge2$ and all $p$, $Z_p(n,m)=\sum_qC_{pq}Z_q(m,n)$ and $Z_p(n,m)\le d_pZ_1(n,m)$. If $T_n\ne0$, then $\lambda_n$ is an eigenvalue of $T_{1,n}$. If $T_n\ne0$ on an orbit $\mathcal N$ as above, the $T_{p,n}$ satisfy (F) of VR0 on $\mathcal N$.*

**⟨1⟩1.** For integers $n,m\ge2$, $Z_p(n,m)$ is the trace at the puncture $p$ of the checkerboard with periods $2n$ in space and $2m$ in time and the coupon $G$ at every vertex.

**Proof.** By cyclicity $Z_p(n,m)=\operatorname{Tr}(B_nA_n)^m$. Put a coupon $G$ at the gap $g$ and the row $t$ whenever $g+t$ is odd, and join $(g,t)$ to $(g\pm1,t+1)$. This is the checkerboard of VR0 ⟨1⟩4 with the other parity. The seam is that of (1). Both periods are even and at least four, so the pairs in one row are disjoint and there are straight cuts between rows and between columns.

**⟨1⟩2.** $Z_p(n,m)=\sum_qC_{pq}Z_q(m,n)$.

**Proof.** Apply A52.1 to the diagram of $Z(m,n)$. The rotation $(i,j)\mapsto(j,-i)$ keeps the parity of $i+j$, exchanges the periods and replaces each coupon by $S(G)=G$. The turned diagram is that of $Z(n,m)$ by ⟨1⟩1.

**⟨1⟩3.** $Z_p(n,m)\le d_pZ_1(n,m)$.

**Proof.** $Z_q\ge0$, $|C_{pq}|\le d_pd_q/\mathcal D_{\mathcal C}$ and $C_{1q}=d_q/\mathcal D_{\mathcal C}$. So ⟨1⟩2 gives $Z_p(n,m)\le d_p\sum_q\mathcal D_{\mathcal C}^{-1}d_qZ_q(m,n)=d_pZ_1(n,m)$.

**⟨1⟩4. QED.** Take $m$th roots in ⟨1⟩3 and let $m\to\infty$ at fixed $n$. This gives $\lVert T_{p,n}\rVert\le\lVert T_{1,n}\rVert$, which is the second claim. On $\mathcal N$, positivity, finite dimension, the assumed nonvanishing and ⟨1⟩2 are the data (F).

## 2. PR163.1. Blocking

**Inputs.** A rule $(u,G)$ on a nontrivial $\mathcal C$, and an integer $r\ge1$. For $0\le a,b\le r-1$ place $G$ on $u^{2r}$ at the gap $r+a-b$, meaning on the strands $r+a-b$ and $r+a-b+1$. Let $G^{(r)}$ be the product of these $r^2$ gates in the order of increasing $a+b$, where an earlier gate acts first and is written further to the right. Gates with equal $a+b$ commute.

**Output PR163.1.** *(i) $(u^r,G^{(r)})$ is a rule on $\mathcal C$.*

*(ii) There is a partial isometry $o\in\operatorname{End}(u^{2r})$, depending only on $G$ and $r$, with this property. Let $O$ be the product of its copies on the $n$ cells of the ring of $2n$ strands $u^r$. Let $T^{(r)}_{p,n}$ be the transfer of $(u^r,G^{(r)})$, which acts on the same space $K_p(u^{2rn})$ as $T_{p,rn}$. For every $n\ge2$ and every simple $p$*
$$
 O\,T^{(r)}_{p,n}\,O^*=T_{p,rn}^{\,r},\qquad T^{(r)}_{p,n}=O^*\,T_{p,rn}^{\,r}\,O .                                  \tag{2}
$$
*So $T^{(r)}_{p,n}$ is unitarily equivalent to $T^{\,r}_{p,rn}$, and $Z^{(r)}_p(n,m)=Z_p(rn,rm)$ for real $m>0$.*

*(iii) Let $T_{rn}\ne0$. Then $T_n^{(r)}\ne0$, $\Lambda^{(r)}_n=r\Lambda_{rn}$ and $Q_n^{(r)}(m)=Q_{rn}(rm)$ for real $m>0$. If $n\ge4$ is even, $\varepsilon^{(r)}_n=\varepsilon_{rn}$. Let $\mathcal N'$ be a doubling orbit such that $T_{n'}\ne0$ on $r\mathcal N'$ and $f=\lim_{n'\in r\mathcal N'}\Lambda_{n'}/n'$ is finite. Then $\kappa^{(r)}_n=\kappa_{rn}$ for $n\in\mathcal N'$, with the limits along $\mathcal N'$ and $r\mathcal N'$.*

*(iv) Suppose $T_{rn}\ne0$ and $\lambda_{rn}$ is a simple eigenvalue of $T_{rn}$. Then $\Omega^{(r)}_n=O^*\Omega_{rn}$ is a unit top vector. For a mark $B$ on a set $S$ of consecutive whole cells of $u^r$ put $B^\flat=O_S^*BO_S$, where $O_S$ is the product of the copies of $o$ on $S$. So $B^\flat$ is a mark on the same cells. For two such marks*
$$
 \langle B_1^\flat;m;B_2^\flat\rangle^{(r)}_n=\langle B_1;rm;B_2\rangle_{rn}\qquad(m\ge1),\qquad
 \langle\Omega_n^{(r)},B^\flat\Omega_n^{(r)}\rangle=\langle\Omega_{rn},B\,\Omega_{rn}\rangle .                    \tag{3}
$$
*If $B^\flat\Omega_n^{(r)}\ne0$, then $B\,\Omega_{rn}\ne0$ and $\operatorname{ov}^{(r)}_n(B^\flat)\ge\operatorname{ov}_{rn}(B)$, with equality if $o$ is unitary. Nothing is claimed for $B_1^\flat B_2^\flat$ at one time, that is for $m=0$. If $B_1$ and $B_2$ lie on one set $S$ of fewer than $n$ consecutive cells, then $B_1B_2$ is a mark on $S$ and (3) applies to $(B_1B_2)^\flat$.*

**⟨1⟩1.** (Translation) $B\mapsto B_{[j]}$ is a unital star homomorphism. It depends on $j$ modulo $2n$ only. If $B=1_{u^a}\otimes B'\otimes1$, then $B_{[j]}=B'_{[j+a]}$. Copies on disjoint sets of strands commute.

**Proof.** The first claim holds because $L$ is unitary. By A1.3, $L_{u^{j+a-1}}=L_{u^a}L_{u^{j-1}}$. By A1.2, $L_{u^a}(1_{u^a}\otimes B'\otimes1)=(B'\otimes1\otimes1_{u^a})L_{u^a}$. This gives the third claim. A full turn commutes with postcomposition by A1.4, which gives the second. For disjoint sets rotate until both lie in the uncut word.

**⟨1⟩2.** Let $\mathcal V\in\operatorname{End}(u^{2r})$ be the product, in the same order, of the gates with $a+b<r-1$ followed by $(G^{1/2})^{\otimes r}$. Then $G^{(r)}=\mathcal V^*\mathcal V\ge0$.

**Proof.** The gates with $a+b=r-1$ sit at the gaps $1,3,\dots,2r-1$, so their product is $G^{\otimes r}$ on $(uu)^r$. The reflection $(a,b)\mapsto(r-1-b,r-1-a)$ keeps $a-b$ and sends $a+b$ to $2(r-1)-(a+b)$. As $G=G^*$, the gates with $a+b>r-1$ multiply to the adjoint of the product of those with $a+b<r-1$.

**⟨1⟩3.** (i) holds.

**Proof.** The nested cup of $u^r$ is symmetric and standard because $R$ is. $(u^r)(u^r)=(uu)^r$ contains $1$, and contains $uu$ because $1\subset uu$. So it generates. Positivity is ⟨1⟩2. As a disk, $G^{(r)}$ is an $r\times r$ array of coupons $G$ joined by strands $u$, with $r$ legs on each of its four sides. The turn built from the nested cup rotates the disk by a quarter. It permutes the array by $(a,b)\mapsto(b,r-1-a)$ or its inverse and replaces every coupon by $S^{\pm1}(G)=G$. So $S(G^{(r)})=G^{(r)}$.

**⟨1⟩4.** On $K_p(u^{2rn})$ let $\mathbf V$ be the product of the copies of $\mathcal V$ on the $n$ cells of $u^r$, and $B^{(r)}_n$ the product of the $G^{(r)}$ at the even gaps of the ring of $u^r$. Then $\mathbf V\,B^{(r)}_n\,\mathbf V^*=T_{p,rn}^{\,r}$.

> **⟨2⟩1.** By ⟨1⟩1 the operator on the left is a product of gates $G_{[g]}$ and half gates $G^{1/2}_{[g]}$ at gaps $g\in\mathbb Z/2rn$. Give the gate $(a,b)$ of the block at the gap $h$ of the $u^r$ ring the position $g=rh+a-b$. Give it the time $t=a+b-(r-1)$ in $\mathbf V^*$, $t=a+b+1$ in $B_n^{(r)}$ and $t=a+b+r+1$ in $\mathbf V$. Then $t$ runs from $0$ to $2r$. At $t=0$ and $t=2r$ there are half gates at every odd $g$. At $0<t<2r$ there is one full gate at every $g\equiv t+1$ modulo $2$ and no other gate.
>
> **Proof.** $\mathbf V^*$ contains $a+b\ge r-1$ at odd $h$, and $\mathbf V$ contains $a+b\le r-1$ at odd $h$. The block at $h$ covers the gaps $rh-w,rh-w+2,\dots,rh+w$ with $w=r-1-|a+b-(r-1)|$. For $0\le t\le r$ this gives $w=r-1-t$ in $\mathbf V^*$, which is empty for $t=r$, and $w=t-1$ in $B_n^{(r)}$, which is empty for $t=0$. For odd $h$ the last gap $rh+r-1-t$ of the first and the first gap $r(h+1)-t+1$ of the second differ by $2$, and the same holds on the other side of $h$. So all gaps of one parity occur once. As $r(h+1)$ is even, the parity is that of $t+1$. For $r\le t\le2r$ replace $t$ by $2r-t$ and $\mathbf V^*$ by $\mathbf V$.
>
> **⟨2⟩2.** The product may be taken in the order of increasing $t$.
>
> **Proof.** Within one factor the order is that of $a+b$, hence of $t$. Consider a gate of $\mathbf V^*$ at time $t$ and a gate of $B^{(r)}_n$ at time $t'\le t$. Then $t\le r-1$. Their gaps differ, on the ring, by at least $r-(r-1-t)-(t'-1)=2+t-t'\ge2$. So they act on disjoint pairs and commute by ⟨1⟩1. The case of $B_n^{(r)}$ and $\mathbf V$ is the reflection of this one. All gates of $\mathbf V^*$ have $t\le r-1$ and all of $\mathbf V$ have $t\ge r+1$, so these two are in order.
>
> **⟨2⟩QED.** In the order of $t$ the product is $A^{1/2}BAB\cdots BA^{1/2}$ with $A=A_{rn}$, $B=B_{rn}$, $r$ factors $B$ and $r-1$ inner factors $A$. This is $(A^{1/2}BA^{1/2})^r$.

**⟨1⟩5.** (ii) holds.

**Proof.** Let $\mathcal V=o\,|\mathcal V|$ be the polar decomposition in the finite-dimensional C\*-algebra $\operatorname{End}(u^{2r})$. By ⟨1⟩2, $|\mathcal V|=(G^{(r)})^{1/2}$, and $o^*o$ is the support of $G^{(r)}$. Cells are disjoint, so $\mathbf V=O\,(A^{(r)}_n)^{1/2}$, where $A_n^{(r)}$ is the odd layer of the new rule. With ⟨1⟩4, $O\,T^{(r)}_{p,n}O^*=\mathbf VB_n^{(r)}\mathbf V^*=T_{p,rn}^{\,r}$. Since $O^*O$ is the support of $A^{(r)}_n$, it fixes $T^{(r)}_{p,n}$ on both sides. This gives the second identity. $O$ maps the support of $T^{(r)}_{p,n}$ isometrically onto that of $T^{\,r}_{p,rn}$ and intertwines them. Both act on one finite-dimensional space, so their kernels have equal dimension.

**⟨1⟩6.** (iii) holds.

**Proof.** Insert (ii) in the definitions. The denominators are positive because $T_{rn}\ne0$. For even $n\ge4$ the size $n/2$ is at least $2$ and $\varepsilon_n^{(r)}=\lambda_{rn}^{-rn/2}Z_1(rn/2,rn)-1=\varepsilon_{rn}$. Along $\mathcal N'$ the density of the new rule is $r^2f$, so $\kappa_n^{(r)}=n(r\Lambda_{rn}-r^2fn)=\kappa_{rn}$.

**⟨1⟩7.** (iv) holds.

> **⟨2⟩1.** Let $P=OO^*$, a product of commuting projections over the cells. Then $P$ fixes $\Omega_{rn}$ and $PT_{1,rn}^{\,r}=T_{1,rn}^{\,r}=T_{1,rn}^{\,r}P$. So $\Omega^{(r)}_n=O^*\Omega_{rn}$ is a unit vector with eigenvalue $\lambda_{rn}^r$.
>
> **Proof.** Use (2), $OO^*O=O$ and $\Omega_{rn}\in K_1(u^{2rn})$ with $\lambda_{rn}>0$, from PR163.0. The new top is simple by (ii).
>
> **⟨2⟩2.** $O\,B^\flat\,\Omega_n^{(r)}=PB\,\Omega_{rn}$ and $\lVert B^\flat\Omega_n^{(r)}\rVert=\lVert PB\,\Omega_{rn}\rVert$.
>
> **Proof.** Let $S^c$ be the other cells, so $O=O_SO_{S^c}$ and $P=P_SP_{S^c}$. All operators on $S$ commute with all operators on $S^c$, and $P_S\Omega_{rn}=\Omega_{rn}$. Thus $B^\flat O^*\Omega_{rn}=O_S^*B\,P_SO_{S^c}^*\Omega_{rn}=O_S^*O_{S^c}^*B\,\Omega_{rn}=O^*B\,\Omega_{rn}$. Apply $O$, and take norms, using $\lVert O^*\xi\rVert=\lVert P\xi\rVert$.
>
> **⟨2⟩QED.** The first number in (3) is $\lambda_{rn}^{-rm}\langle OB_1^{\flat*}\Omega_n^{(r)},T_{1,rn}^{\,rm}\,OB_2^\flat\Omega_n^{(r)}\rangle$ by (2). Use ⟨2⟩2 for $B_1^*$ and $B_2$, and ⟨2⟩1 to absorb $P$. The second is $\langle O^*\Omega_{rn},O^*B\,\Omega_{rn}\rangle=\langle P\Omega_{rn},B\,\Omega_{rn}\rangle$. For the overlaps the numerators agree and $0<\lVert B^\flat\Omega_n^{(r)}\rVert=\lVert PB\,\Omega_{rn}\rVert\le\lVert B\,\Omega_{rn}\rVert$, with equality if $P=1$.

**⟨1⟩8. QED.** Steps ⟨1⟩3 and ⟨1⟩5–7.

## 3. PR163.2. Products on one schedule

**Inputs.** Nontrivial unitary fusion categories $\mathcal B_1,\dots,\mathcal B_N$, $N\ge1$. For **every** $i$ a rule $(u_i,G_i)$ on $\mathcal B_i$ with $T^{(i)}_n\ne0$ on $\{\nu_i2^k\}$, $\nu_i\ge4$ even. Superscripts $(i)$ denote its quantities. Put $r_i=\nu_i/2$ and, with PR163.1,
$$
 \widehat u=\boxtimes_iu_i^{r_i},\qquad\widehat G=\boxtimes_iG_i^{(r_i)}\qquad\text{on }\ \widehat{\mathcal B}=\boxtimes_i\mathcal B_i .
$$

**Output PR163.2.** *Let $n\in\mathcal N_4:=\{4\cdot2^k:k\ge0\}$.*

*(i) $(\widehat u,\widehat G)$ is a rule on $\widehat{\mathcal B}$, nonzero on $\mathcal N_4$. For simple punctures $p_i$ of $\mathcal B_i$ its transfer at $(p_i)_i$ is $\bigotimes_iT^{(i),(r_i)}_{p_i,n}$, which is unitarily equivalent to $\bigotimes_i\big(T^{(i)}_{p_i,r_in}\big)^{r_i}$.*

*(ii) $\widehat Q_n(m)=\prod_iQ^{(i)}_{r_in}(r_im)$, $1+\widehat\varepsilon_n=\prod_i(1+\varepsilon^{(i)}_{r_in})$ for $n\in2\mathcal N_4$, and $\widehat\kappa_n=\sum_i\kappa^{(i)}_{r_in}$ if every $f_i$ is finite. So (H) holds for $(\widehat u,\widehat G)$ if and only if it holds for every $(u_i,G_i)$.*

*(iii) Suppose there are $\delta\in(0,1)$ and dyadic $K_i\ge2$ with $Q^{(i)}_n(K_in)\le2-\delta$ at all late $n\in\{\nu_i2^k\}$, for every $i$. Choose an integer $j\ge0$ with $(1-\delta)^{2^j}\le1/(2N)$ and put $K=2^j\max_iK_i$. Then $\widehat Q_n(Kn)\le e^{1/2}<2$ at all late $n\in\mathcal N_4$. (H) is not used.*

*(iv) At sizes where every $\lambda^{(i)}_{r_in}$ is simple, $\widehat\Omega_n=\bigotimes_i\Omega^{(i),(r_i)}_n$. The marks on $s$ cells form $\bigotimes_i\operatorname{End}(u_i^{2r_is})$. On product marks the numbers $\langle\,\cdot\,;m;\,\cdot\,\rangle$ are products over $i$, and so is $\operatorname{ov}$ if all its factors are defined.*

**⟨1⟩1.** (i) holds.

**Proof.** $r_in=\nu_i2^{k+1}$ lies on the orbit of the $i$th rule for $n=4\cdot2^k$. By PR163.1 each factor is a rule, nonzero at $n$. $\widehat u\,\widehat u=\boxtimes_i(u_i^{r_i}u_i^{r_i})$ contains $1$ and each object $x_i\boxtimes1$ with $x_i\subset u_i^{r_i}u_i^{r_i}$, so it generates. Cups, adjoints and $S$ act factorwise. By PR86.1 ⟨1⟩1 the simple punctures are the tuples, and the spaces, metrics, moves $L$ and copies (1) are tensor products. So the two layers, their square roots and $T$ factor. Use (2). At $n\in\mathcal N_4$ the unit block is a tensor product of nonzero operators by PR163.0.

**⟨1⟩2.** (ii) holds.

**Proof.** Traces, norms and dimensions $d_{(p_i)}=\prod_id_{p_i}$ are multiplicative. Use PR163.1(iii). Every $\varepsilon\ge0$ by VR3(i), whose data (F) are PR163.0, so a bound on the product bounds each factor. The sizes $r_in$, $n\in2\mathcal N_4$, are all sizes of $2\{\nu_i2^k\}$ except $2\nu_i$, at which $\varepsilon^{(i)}$ is one finite number.

**⟨1⟩3.** (iii) holds.

**Proof.** Let $s=K/K_i\ge2^j$. One top eigenvalue in the unit puncture, given by PR163.0, contributes $1$ to $Q^{(i)}_n(K_in)$. The others contribute $\sum_\alpha w_\alpha x_\alpha\le1-\delta$, with weights $w_\alpha\ge1$ and $x_\alpha\in[0,1]$. As $w_\alpha\le w_\alpha^s$, $Q^{(i)}_n(Kn)-1=\sum_\alpha w_\alpha x_\alpha^s\le\big(\sum_\alpha w_\alpha x_\alpha\big)^s\le\frac1{2N}$. By (ii), $\widehat Q_n(Kn)\le(1+\frac1{2N})^N\le e^{1/2}$.

**⟨1⟩4.** (iv) holds.

**Proof.** Tensor products of simple top vectors are the top vector of the product. $\operatorname{End}(\boxtimes_iX_i)=\bigotimes_i\operatorname{End}(X_i)$ at $X_i=u_i^{2r_is}$. Inner products of product vectors factor.

**⟨1⟩5. QED.** Steps ⟨1⟩1–4.

## 4. PR163.3. Complete seam multiplicities of the forgetful functor

**Inputs.** A nontrivial unitary fusion category $\mathcal C$, $\mathcal Z=Z(\mathcal C)$ with braiding $c_{a,b}=e^a_{\mathsf Fb}:ab\to ba$. For $x,y\in\operatorname{Irr}\mathcal Z$ let $(x,y)$ be the object $xy$ with half-braiding
$$
 e^{(x,y)}_b=(c_{x,b}\otimes1_y)(1_x\otimes c_{b,y}^{-1}):\ xy\,b\to b\,xy\qquad(b\in\mathcal Z).                           \tag{4}
$$
Put $v_y=\dim\operatorname{Hom}_{\mathcal C}(\mathsf Fy,1)$.

**Output PR163.3.** *(i) The $(x,y)$ are the simple punctures of $\mathcal Z$, once each. The multiplicities of PR54.1 for $J=\mathsf F$ are*
$$
 m_{(x,y),z}=\delta_{xz}\,v_y .                                                                                      \tag{5}
$$
*(ii) Let $(u,G)$ be a rule on $\mathcal Z$. Then $(\mathsf Fu,\mathsf FG)$ is a rule on $\mathcal C$. For every $n\ge2$ and every simple $z\in\mathcal Z$, with primes for the transfers on $\mathcal C$,*
$$
 T'_{z,n}\cong\bigoplus_yT_{(z,y),n}\otimes1_{\mathbb C^{v_y}}                                                         \tag{6}
$$
*by a unitary equivalence, with no further summand. So $\dim K'_z(\mathsf Fu^{2n})=\sum_yv_y\dim K_{(z,y)}(u^{2n})$, and ranks and traces obey the same formula. The unit $(1,1)$ occurs only for $z=1$, and there once.*

*(iii) Let $T_n\ne0$ on an orbit $\mathcal N$ as in §1. Then $\lambda'_n=\lambda_n$ and $Q'_n(m)=\lambda_n^{-m}\sum_{z,y}d_zv_yZ_{(z,y)}(n,m)\le Q_n(m)$ on $\mathcal N$, and $1+\varepsilon_n\le1+\varepsilon'_n\le\mathcal D_{\mathcal C}(1+\varepsilon_n)$ on $2\mathcal N$.*

*(iv) At sizes of such an orbit where $\lambda_n$ is a simple eigenvalue of $T_n$, $\Omega'_n=\mathsf F\Omega_n$. For marks $B_1,B_2$ of the source, $\langle\mathsf FB_1;m;\mathsf FB_2\rangle'_n=\langle B_1;m;B_2\rangle_n$. For a source mark $B$, $\operatorname{ov}'_n(\mathsf FB)=\operatorname{ov}_n(B)$ whenever either is defined. For a mark $B'$ on $s<n$ cells of the target that is not an image, $\langle\Omega'_n,B'\Omega'_n\rangle=\langle\Omega_n,E(B')\Omega_n\rangle$ with the expectation $E$ of PR54.2, for all large $n$. If $B'\Omega'_n\ne0$, then $\operatorname{ov}'_n(B')\le\operatorname{ov}_n(E(B'))$ if $E(B')\Omega_n\ne0$, and $\operatorname{ov}'_n(B')=0$ otherwise.*

**⟨1⟩1.** The $(x,y)$ are the simple punctures of $\mathcal Z$, once each.

**Proof.** $\mathcal Z$ is modular by Müger's Theorem 6.4. By his Theorem 7.10 the two functors $x\mapsto(x,c_{x,-})$ and $y\mapsto(y,c_{-,y}^{-1})$ combine to an equivalence of $\mathcal Z\boxtimes\widetilde{\mathcal Z}$ with $Z(\mathcal Z)$. Their product has the half-braiding (4).

**⟨1⟩2.** For $X\in\mathcal Z$ use the modules of PR54.1, $M_{(x,y)}^X=\operatorname{Hom}_{\mathcal Z}(X,xy)$ and $M_z'^{\mathsf FX}=\operatorname{Hom}_{\mathcal C}(\mathsf FX,\mathsf Fz)$. For $\psi\in\operatorname{Hom}_{\mathcal C}(\mathsf Fy,1)$ the map $\Theta_\psi\phi=(1_x\otimes\psi)\,\mathsf F\phi$ from $M_{(x,y)}^X$ to $M_x'^{\mathsf FX}$ intertwines each tube $[t]$ with its image $[\mathsf Ft]$.

> **⟨2⟩1.** For $b\in\mathcal Z$, $(1_x\otimes\psi\otimes1_b)(e_b^{(x,y)})^*=(e^x_{\mathsf Fb})^*(1_b\otimes1_x\otimes\psi)$ as morphisms $b\,x\,y\to x\,b$ of $\mathcal C$.
>
> **Proof.** By unitarity $(e_b^{(x,y)})^*=(1_x\otimes c_{b,y})(c_{x,b}^*\otimes1_y)$. Here $c_{b,y}=e^b_{\mathsf Fy}$ is the half-braiding **of $b$** at the object $\mathsf Fy$ of $\mathcal C$. It is natural for every morphism of $\mathcal C$ in that object. So $(\psi\otimes1_b)e^b_{\mathsf Fy}=e^b_1(1_b\otimes\psi)=1_b\otimes\psi$. The remaining factor is $c_{x,b}^*=(e^x_{\mathsf Fb})^*$, which acts on other tensor factors than $\psi$.
>
> **⟨2⟩QED.** The action of $t:Xb\to bX$ in PR54.1 is $\rho_{(x,y)}([t])\phi=\operatorname{ptr}_b\big((e_b^{(x,y)})^*(1_b\otimes\phi)t\big)$. Apply $\mathsf F$, which commutes with the partial trace by PR54.1 ⟨1⟩1. Compose with $1_x\otimes\psi$ and use ⟨2⟩1. The result is $\rho'_x([\mathsf Ft])\Theta_\psi\phi$.

**⟨1⟩3.** $m_{(x,y),x}\ge v_y$.

**Proof.** Take $X$ containing $xy$ and all simples of $\mathcal Z$. $M^X_{(x,y)}$ is irreducible, and $\Theta_\psi^*\Theta_{\psi'}$ commutes with the tubes. So it is a scalar $h(\psi,\psi')$. If $h(\psi,\psi)=0$, then $\Theta_\psi=0$. Apply it to a coisometry $\phi:X\to xy$ to get $1_x\otimes\psi=0$, hence $\psi=0$. So the form $h$ is positive definite and $M'_x$ contains $v_y$ independent copies.

**⟨1⟩4.** For all $X,z\in\mathcal Z$, $\dim\operatorname{Hom}_{\mathcal C}(\mathsf FX,\mathsf Fz)=\sum_yv_y\dim\operatorname{Hom}_{\mathcal Z}(X,zy)$.

**Proof.** Let $I$ be the right adjoint of $\mathsf F$. Then
$$
 \operatorname{Hom}_{\mathcal C}(\mathsf FX,\mathsf Fz)\cong\operatorname{Hom}_{\mathcal C}(\mathsf F(\bar zX),1)\cong\operatorname{Hom}_{\mathcal Z}(\bar zX,I(1))\cong\operatorname{Hom}_{\mathcal Z}(X,z\,I(1)),
$$
and $I(1)\cong\bigoplus_yv_y\,y$, since $\dim\operatorname{Hom}_{\mathcal Z}(y,I(1))=\dim\operatorname{Hom}_{\mathcal C}(\mathsf Fy,1)$.

**⟨1⟩5.** (i) holds.

**Proof.** $\mathsf F$ is dominant and unitary, and both categories are nontrivial, so PR54.1 applies. For $X$ of full support it gives $\dim M_z'^{\mathsf FX}=\sum_{(x,y)}m_{(x,y),z}\dim M^X_{(x,y)}$, with all $\dim M^X_{(x,y)}>0$. By ⟨1⟩4 the left side is $\sum_yv_y\dim M^X_{(z,y)}$. With ⟨1⟩3 and $m\ge0$, equality holds term by term.

**⟨1⟩6.** (ii) holds.

> **⟨2⟩1.** The decomposition PR54.1 (1) holds for every object $X$ of the source, with the same multiplicities, and also for the actions on $K$ in place of $M$.
>
> **Proof.** Let $X^+=X\oplus U$ with $U$ the sum of all simples. PR54.1 (1) holds at $X^+$. The projection onto $X$ gives a corner of the tube algebra with unit side. By PR54.1 ⟨1⟩3⟨2⟩1 this corner is $T_X$, it acts on the ranges $M_p^X$ and $M_z'^{JX}$, and it is compatible with $\Phi$. Restrict the module isomorphism to this corner. A summand with $M_p^X=0$ contributes nothing. For $K$ transpose as in PR54.2 ⟨1⟩1.
>
> **⟨2⟩2.** $T_{p,n}$ is the action of one positive tube element $\tau_n$, the same for all $p$, and $T'_{z,n}$ is the action of its image.
>
> **Proof.** By PR54.2 ⟨1⟩1 each copy (1) of $G$ or $G^{1/2}$ is the action of a tube element, and $\mathsf F$ sends it to the copy of the image. This uses the moves of A1 for the strand $u$ and not a unit in $u$. Products and adjoints are preserved, and $\mathsf F(G^{1/2})=(\mathsf FG)^{1/2}$.
>
> **⟨2⟩3.** $(\mathsf Fu,\mathsf FG)$ is a rule.
>
> **Proof.** $\mathsf F$ preserves adjoints, tensor products and the given cup, hence positivity and $S$. $\mathsf F(uu)$ contains $1$. Some power of $uu$ contains all simples of $\mathcal Z$, so its image contains all simples of $\mathcal C$ by dominance.
>
> **⟨2⟩QED.** ⟨2⟩1–2 and (5) give (6). For the unit, $v_1=1$ and $m_{(1,1),z}=\delta_{1z}$.

**⟨1⟩7.** (iii) holds.

**Proof.** The largest eigenvalue occurs in $T_{(1,1),n}$ by PR163.0, and this block occurs in (6). The formula for $Q'$ is the trace of (6), and $v_y\le d_y$. For the heat, (6) at $z=1$ gives $1+\varepsilon'_n=\lambda_n^{-n/2}\sum_yv_yZ_{(1,y)}(n/2,n)$, with the term $1+\varepsilon_n$ at $y=1$. By PR163.0, $Z_{(1,y)}(n/2,n)\le d_yZ_{(1,1)}(n/2,n)$. By VR2(ii) for $\mathcal C$, $\sum_yv_yd_y=\mathcal D_{\mathcal C}$.

**⟨1⟩8.** (iv) holds.

**Proof.** The cell $uu$ contains $1$ and generates, so PR54.2 applies with $V=uu$. By its ⟨1⟩2, $\iota_nf=\mathsf Ff$ is an isometry of the unit spaces that intertwines all tubes with their images, also at small $n$ by ⟨1⟩6⟨2⟩1. This gives the statements for images. By (6) the block of the unit $(1,1)$ occurs once in $T'_n$, so $\lambda_n$ is simple there and $\Omega'_n$ is a unit top vector. The expectation formula is PR54.2 (3). $E$ is a trace-preserving conditional expectation onto a star subalgebra, so $E(B')^*E(B')\le E(B'^*B')$. Hence $\lVert E(B')\Omega_n\rVert\le\lVert B'\Omega'_n\rVert$, with equal numerators in the two overlaps.

**⟨1⟩9. QED.** Steps ⟨1⟩1 and ⟨1⟩5–8.

## 5. PR163.4. The reduction for one input category

**Inputs.**

1. An arbitrary nontrivial unitary fusion category $\mathcal C$.
2. A unitary braided equivalence $Z(\mathcal C)\simeq\mathcal B_1\boxtimes\cdots\boxtimes\mathcal B_N$ with every $\mathcal B_i$ a *prime* unitary modular category. Prime means **nontrivial** and prime in Müger's sense. His Definition 4.4 alone also admits the trivial category.
3. For **every** $i=1,\dots,N$ a rule $(u_i,G_i)$ on the fusion category $\mathcal B_i$ that passes on some orbit $\{\nu_i2^k\}$, $\nu_i\ge4$ even. Its braiding does not enter the rule.

**Output PR163.4.** *(i) An equivalence as in 2 exists for every such $\mathcal C$, with $1\le N\le2\log_2\mathcal D_{\mathcal C}$.*

*(ii) With $\widehat u,\widehat G,r_i$ of §3 put $u=\mathsf F\widehat u$ and $G=\mathsf F\widehat G$. Then $(u,G)$ is a rule on $\mathcal C$ that passes on $\mathcal N_4$. It satisfies (G) with the $K$ of PR163.2(iii). For $n,m\in\mathcal N_4$ and simple $z=(z_i)_i$, with $y=(y_i)_i$ running over the simples of $Z(\mathcal C)$,*
$$
 T_{z,n}\cong\bigoplus_y\Big(\bigotimes_i\big(T^{(i)}_{(z_i,y_i),r_in}\big)^{r_i}\Big)\otimes1_{\mathbb C^{v_y}},\qquad
 Z_z(n,m)=\sum_yv_y\prod_iZ^{(i)}_{(z_i,y_i)}(r_in,r_im) .                                                            \tag{7}
$$
*(iii) $\kappa_n=\sum_i\kappa^{(i)}_{r_in}$ on $\mathcal N_4$, and $\prod_i(1+\varepsilon^{(i)}_{r_in})\le1+\varepsilon_n\le\mathcal D_{\mathcal C}\prod_i(1+\varepsilon^{(i)}_{r_in})$ on $2\mathcal N_4$.*

*(iv) If in 3 only (G) is assumed for every $i$, then $(u,G)$ satisfies (G). If only (H) and $T^{(i)}_n\ne0$ are assumed for every $i$, it satisfies (H).*

*(v) Let $B_1,B_2$ be marks of the $i$th rule on the $2r_is$ strands of $s$ whole cells of $u_i^{r_i}$. The image in $\mathcal C$ of $B_a^\flat$ in the $i$th factor and $1$ in the others is a mark on the corresponding $s$ cells. At late $n\in\mathcal N_4$ and for $m\ge1$ its two-point number is $\langle B_1;r_im;B_2\rangle^{(i)}_{r_in}$, and its vacuum expectation is that of $B_a$.*

**⟨1⟩1.** (i) holds.

**Proof.** $Z(\mathcal C)$ is unitary and modular, of dimension $\mathcal D_{\mathcal C}^2\ge4$, by Müger's Theorems 4.14 and 6.4. His Theorem 4.5 gives a product of prime modular categories, obtained by splitting off modular full subcategories and their centralisers. Drop trivial factors. At least one remains. Each factor is unitary as a full subcategory. The functor $(x_i)_i\mapsto x_1\cdots x_N$ has the braidings as tensor structure. They are unitary, so the equivalence is unitary. Each nontrivial factor has dimension at least $2$, so $2^N\le\mathcal D_{\mathcal C}^2$.

**⟨1⟩2.** (ii)–(iv) hold.

**Proof.** Transport $(\widehat u,\widehat G)$ to $Z(\mathcal C)$ by the equivalence, which is unitary and changes no trace, and apply PR163.3. The half-braiding (4) factors, because the braiding of the product does. So $(x,y)$ is the tuple $((x_i,y_i))_i$. (7) is PR163.2(i) in (6). For (G), $Q_n(Kn)\le\widehat Q_n(Kn)\le e^{1/2}$ at late $n$ by PR163.3(iii) and PR163.2(iii). For (H) and (iii) use PR163.2(ii) and PR163.3(iii), with $\lambda_n=\widehat\lambda_n$. Neither argument uses the other test.

**⟨1⟩3.** (v) holds.

**Proof.** At late $n$ all tops are simple. Apply PR163.1(iv), then PR163.2(iv) with the mark $1$ in the other factors, whose normalised numbers are $1$, then PR163.3(iv) for image marks.

**⟨1⟩4. QED.** Steps ⟨1⟩1–3.

## 6. PR163.5. What is equivalent

**Output PR163.5.** *(i) For given $(u,G)$ and $\mathcal N$ with $T_n\ne0$ on $\mathcal N$, passing holds if and only if the two inequalities of the [PR151 conjecture](../vacuum-return/README.md#the-remaining-obstruction) hold for some $K=2^J$, $J\ge1$, with $f$ finite. The $K$ in (G) and the $K$ in the strict ratio may differ.*

*(ii) The following two statements are equivalent.*

- *(All) For every nontrivial unitary fusion category $\mathcal C$, $\mathrm P(\mathcal C)$.*
- *(Prime) For every prime unitary modular category $\mathcal B$, $\mathrm P(\mathcal B)$.*

*The same holds if* passing *is replaced by (G) in both.*

**⟨1⟩1.** (i) holds.

**Proof.** By PR163.0 the data (F) hold on $\mathcal N$. If (G) and (H) hold, VR5 (a)⇒(b) gives the ratio and VR5.1 the Casimir bound with finite $f$. Conversely VR5 ⟨1⟩3 gives (G) from the ratio without (H), and VR5.1 then gives (H) from the Casimir bound.

**⟨1⟩2.** (Prime) implies (All).

**Proof.** Given $\mathcal C$, take factors by PR163.4(i) and a passing rule on each by (Prime). Apply PR163.4(ii), or (iv) for (G) alone.

**⟨1⟩3.** (All) implies (Prime).

**Proof.** A prime unitary modular category is a nontrivial unitary fusion category. This is specialisation.

**⟨1⟩4. QED.** Steps ⟨1⟩1–3. No step shows that $\mathrm P(\mathcal C)$ for one $\mathcal C$ implies $\mathrm P(\mathcal B_i)$ for a factor of $Z(\mathcal C)$, or $\mathrm P(Z(\mathcal C))$.
