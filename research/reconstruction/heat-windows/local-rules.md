# Which local rules meet the closed hypotheses, and on which category?

*23 December 2026. PR162, outputs HF7–HF8, by Claude Opus 5.6. HF7.1 comes from a second, independent Claude Opus 5.6 module, see [Provenance](README.md#provenance). [Guide, scope and limitations](README.md) · [HF0–HF6, HF9, HF10](proof.md)*

**Question.** HF5 takes a compact family with an exact turn as given. Which local rules supply one, and is the category on which they act the given one?

**Answer.** On the **given** category every coupon with one reflection symmetry supplies an exactly turned positive transfer (HF7). For two different constant limits in one connected family we use the canonical algebra of the **enveloping** category. So HF8 is a statement about $\mathcal E=\mathcal C\boxtimes\mathcal C^{\rm mp}$. **It supplies no transfer on $\mathcal C$**, and we do not discuss how to pass from $\mathcal E$ to $\mathcal C$.

| Output | Category of the transfer | What it gives | What it does not give |
|---|---|---|---|
| HF7 | The given $\mathcal C$, any strand with a symmetric standard cup | Positivity and the exact turn at all sizes, data (F) if $T_1(G)\ne0$, and compact families for HF5 | A non-summable member, a common heat bound |
| HF7.1 | The given $\mathcal C$, the strand of VR0(iv) | A compact convex family of strictly positive rules that contains a member contracting to a constant limit, for suitable bounds | A non-summable member, a common heat bound, nonemptiness for all bounds. The contracting member itself has bounded heat |
| HF8 | $\mathcal E=\mathcal C\boxtimes\mathcal C^{\rm mp}$, strand $\mathcal A=\bigoplus_ii\boxtimes\bar i$ | A connected family with two different constant ends, and a member with $\varepsilon_n\ge\varepsilon_0(\mathcal E)$ for every $n\in2\mathcal N$ | A transfer on $\mathcal C$, a non-summable member, exclusion of several vacua |

No marked operator, local algebra, density or product is treated here. HF0–HF6, HF9 and HF10 do not depend on this file.

## 1. HF7. A rule on the given category

**Inputs.** $\mathcal C$ is a unitary fusion category. $u\in\mathcal C$ is a nonzero object identified with its dual so that one map $R:1\to uu$ serves as both standard cups, as in [VR0(iv)](../vacuum-return/closed.md#1-families-of-transfers). It may be reducible. For $z=p$ simple in $Z(\mathcal C)$, $K_{p,n}=\operatorname{Hom}(Fp,u^{\otimes2n})$ has the trace inner product of [A1 §1](../../annulus-lattice.md#1-setting). $L_u$ is the bend of the first strand to the last place, which is unitary by A1 item 1. Torus diagrams are evaluated as in [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace).

**Coupons and reflections.** $V=\operatorname{Hom}(1,u^{\otimes4})$, with the legs named $L,B,R,T$ in counterclockwise order. Moving the first leg to the last place is a unitary $\mathsf r$ on $V$ with $\mathsf r^4=1$, by A1 item 4 at $p=1$. Let $U=u^{\otimes4}$ with the nested cup $R_U$ and put $\vartheta_0G=(1_U\otimes G^*)R_U$ for $G\in V$. This is $G^*$ with its four legs bent back in the reversed order. By ⟨1⟩1 below, $\vartheta_0$ is antiunitary, $\vartheta_0^2=1$ and $\vartheta_0\mathsf r\vartheta_0=\mathsf r^{-1}$. So the products of $\vartheta_0$ with powers of $\mathsf r$ represent the reflections of the square. Denote by $\vartheta_x$ the one with $L\leftrightarrow R$, by $\vartheta_y$ the one with $B\leftrightarrow T$, and by $\vartheta$ the one with $L\leftrightarrow B$, $R\leftrightarrow T$. On positions $\vartheta(i,j)=(j,i)$ and
$$
\vartheta\vartheta_x=\vartheta_y\vartheta,\qquad\vartheta_x\vartheta_y=\vartheta_y\vartheta_x .\tag{L1}
$$
Put $V_{\mathbb R}=\{G\in V:\vartheta G=G\}$, a real form of $V$.

**The rule of $G$.** On the vertices $(i,j)\in\mathbb Z/2n\times\mathbb Z/2m$ of the square grid, with nearest-neighbour edges labelled $u$, put $G$ at (even, even), $\vartheta_xG$ at (odd, even), $\vartheta_yG$ at (even, odd) and $\vartheta_x\vartheta_yG$ at (odd, odd). The torus diagram is the quotient of the grid in the plane. At a period of length two the two edges between the same two vertices are both kept. Edges are contracted with $R^*$. The spatial cut is one fixed vertical line between the columns $2n-1$ and $0$. $P_{p,n}(G)$ on $K_{p,n}$ is the operator of the row $j=0$, and $T_{p,n}(G)=P_{p,n}(G)^*P_{p,n}(G)$.

**Output HF7.** *(i) For every $G\in V_{\mathbb R}$ and all integers $n,m\ge1$, $T_{p,n}(G)\ge0$ and $Z(n,m)=C\,Z(m,n)$ with $Z_p(n,m)=\operatorname{Tr}T_{p,n}(G)^m$. No positivity of $G$ is assumed.*

*(ii) If $T_n(G)\ne0$ for one $n\ge1$, then $T_n(G)\ne0$ for all $n\ge1$. So data (F) hold on every doubling orbit if and only if $T_1(G)\ne0$.*

*(iii) For $c>0$ the set $\mathcal X_c=\{G\in V_{\mathbb R}:\lVert G\rVert=1,\ \lVert T_1(G)\rVert\ge c\}$ is compact, and if it is nonempty every nonempty closed subset satisfies the inputs of HF5 when $\mathcal C$ is nontrivial. The two-cup coupon $G_0$, with one cup joining $L,B$ and one joining $R,T$, lies in $V_{\mathbb R}$, and $T_{p,n}(G_0)$ is $d_u^{2n}$ times a projection of rank $\dim\operatorname{Hom}(Fp,1)$. So $\mathcal X_c\ne\varnothing$ for small $c$.*

**⟨1⟩1.** $\vartheta_0$ is antiunitary, $\vartheta_0^2=1$ and $\vartheta_0\mathsf r\vartheta_0=\mathsf r^{-1}$. So (L1) holds.

> **⟨2⟩1.** The first two claims.
>
> **Proof.** The cup is symmetric, so $R_U$ serves as both standard cups of $U$. By (P) of A1 §1 and cyclicity, $(\vartheta_0G)^*\vartheta_0H=R_U^*(1\otimes GH^*)R_U=\operatorname{Tr}_U(GH^*)=H^*G$. By the zigzag, $\vartheta_0^2G=(1_U\otimes R_U^*)(1_U\otimes1_U\otimes G)R_U=(1_U\otimes R_U^*)(R_U\otimes1_U)G=G$.
>
> **⟨2⟩2.** The third claim.
>
> **Proof.** At $p=1$, $\mathsf rG$ removes the first leg by a cap $R^*$ and reinserts it at the last place by a cup $R$. $\vartheta_0$ reverses the order of the legs and takes the symmetric cap and cup to themselves. So $\vartheta_0\mathsf r\vartheta_0$ removes the last leg and reinserts it at the first place. This is $\mathsf r^{-1}$ by the zigzags.
>
> **⟨2⟩3. QED.** With $\mathsf r^4=1$, the maps $\mathsf r$ and $\vartheta_0$ define an action of the dihedral group of the square on $V$. The relations (L1) hold in that group, where they are read off from the permutations of the legs. Faithfulness of the action is not needed.

**⟨1⟩2.** The operator of the row $j=1$ is $P_{p,n}(G)^*$, and $\operatorname{Tr}T_{p,n}(G)^m$ is the evaluation of the $2n\times2m$ torus diagram.

**Proof.** Reflection in the horizontal line between the rows $0$ and $1$ exchanges $G\leftrightarrow\vartheta_yG$ and $\vartheta_xG\leftrightarrow\vartheta_x\vartheta_yG$, by (L1). The spatial cut is the same vertical line in both rows. By A52.1 ⟨1⟩1 the reflected band has the adjoint operator, seam included. One time period consists of two rows.

**⟨1⟩3.** The diagram is invariant under the quarter turn $r(i,j)=(1-j,i)$, which exchanges the two periods.

**Proof.** $r=\vartheta_x\vartheta$ on positions, with $\vartheta_x(i,j)=(1-i,j)$. On coupons $\vartheta_x\vartheta$ is the corresponding unitary rotation of the legs. By $\vartheta G=G$ and (L1), it takes the coupons at $(0,0)$, $(1,0)$, $(1,1)$, $(0,1)$ to $\vartheta_xG$, $\vartheta_x\vartheta\vartheta_xG=\vartheta_x\vartheta_yG$, $\vartheta_x\vartheta\vartheta_x\vartheta_yG=\vartheta_yG$ and $\vartheta_x\vartheta\vartheta_yG=G$. These are the coupons at the images $(1,0)$, $(1,1)$, $(0,1)$, $(0,0)$. The pattern has period two in both directions. The cups are symmetric, so rotated edges are contracted by the same map.

**⟨1⟩4.** (i) holds.

**Proof.** $P^*P\ge0$. By ⟨1⟩3 the $2n\times2m$ diagram read with space as the new time is the $2m\times2n$ diagram. The pattern is invariant under the quarter turn in either sense, since it is invariant under one. So this holds for the sense used in A52.1. By ⟨1⟩2 and A52.1, $Z(m,n)=C\,Z(n,m)$ for all $n,m\ge1$. Exchange the names $n$ and $m$. No relation $C^2=1$ is used.

**⟨1⟩5.** (ii) holds.

**Proof.** The first row of $C$ is $(d_p/\mathcal D)_p$. By (i), $\mathcal DZ_1(m,n)=\sum_pd_pZ_p(n,m)$ for all $n,m\ge1$. If $T_n\ne0$ the right side is positive, so $T_m\ne0$.

**⟨1⟩6.** The claims on $G_0$ hold.

> **⟨2⟩1.** $\vartheta G_0=G_0$, and in the row $j=0$ the output strands $2k,2k+1$ are joined by cups and the input strands $2k+1,2k+2$ by caps, for $k\in\mathbb Z/n$. The last cap joins the strands $2n-1$ and $0$ through the seam.
>
> **Proof.** $\vartheta$ preserves the pairing $\{L,B\},\{R,T\}$ and takes a symmetric cup to itself. The coupon $\vartheta_xG_0$ at odd $i$ pairs $R,B$ and $L,T$. The edge from an even $i$ to $i+1$ joins $R,T$ there to $L,T$ at $i+1$. The edge from an odd $i$ to $i+1$ joins $R,B$ to $L,B$ at $i+1$. Use the zigzags. No closed loop occurs in a row.
>
> **⟨2⟩2.** Let $A:\operatorname{Hom}(Fp,1)\to K_{p,n}$, $Af=R^{\otimes n}f$, and $B=L_uA$. Then $P_{p,n}(G_0)=AB^*$ and $A^*A=B^*B=d_u^n$.
>
> **Proof.** $R^*R=d_u$ gives $A^*A$, and $L_u$ is unitary. $L_uAf$ has cups on the pairs $(1,2),\dots,(2n-1,0)$, the last one through the seam. The other passage gives the same vector, since $L_u^2A=L_{uu}A=A$. Here use A1 item 3 and, for the first cup $R:1\to uu$, the rule $L_{X'}((T\otimes S)f)=(S\otimes T)L_Xf$ of [A47.1 ⟨1⟩2 ⟨2⟩2](../../torus-words.md#1-cutting-the-torus), which A52.1 ⟨1⟩1 extends to arbitrary objects. By A52.1 ⟨1⟩1 the caps through the seam form its adjoint.
>
> **⟨2⟩3. QED.** $P^*P=BA^*AB^*=d_u^nBB^*$, and $BB^*$ is $d_u^n$ times the projection onto the range of $B$, of dimension $\dim\operatorname{Hom}(Fp,1)$. At $p=1$ this is one.

**⟨1⟩7. QED.** For (iii), $T_{p,n}(G)$ is a polynomial in the real coordinates of $G\in V_{\mathbb R}$, on spaces that do not depend on $G$. So $\mathcal X_c$ is closed and bounded, and (ii) gives data (F) at every point. The last sentence is ⟨1⟩6 after scaling $G_0$ to norm one.

**What HF7 adds to VR0(iv).** There the coupon is positive and the transfer is built from its square roots. Here positivity comes from two reflected rows, and only the reality condition $\vartheta G=G$ is imposed. HF7 says nothing about which $G$ are summable.

**Output HF7.1.** *Let $\mathcal C$ be nontrivial, and let $u=1\oplus w\in\mathcal C$ be symmetrically self-dual with $uu$ generating, as in [VR2(ii)](../vacuum-return/closed.md#3-a-gap-in-kappa-and-what-closed-conditions-cannot-do). With $S$ the quarter turn of VR0(iv) put, for $0<\eta<R_0$,*
$$
\mathcal X_u(\eta,R_0)=\{F\in\operatorname{End}(uu):S(F)=F=F^*,\ \eta1\le F\le R_01\}.
$$
*(i) This set is compact and convex. **If it is nonempty**, the transfers $T_{p,n}=A^{1/2}BA^{1/2}$ of VR0(iv) make it a family with the inputs of HF5 on every orbit $\mathcal N=\{\nu2^k\}$ with $\nu\ge4$ even. (ii) Fix such an orbit. There is $s_0>0$ and for each $\eta\in(0,s_0]$ a number $R_0(\eta)$, both depending on $\mathcal C,u$ and the orbit, such that for all $R_0\ge R_0(\eta)$ the set contains a member with $\varepsilon_n\to0$ along the orbit and limit vector $v^0_p=\dim\operatorname{Hom}(Fp,1)$. (iii) For every $\eta>0$ the set is empty if $R_0-\eta$ is positive and small enough, depending on $\mathcal C,u,\eta$.*

**⟨1⟩1.** (i) holds.

**Proof.** $S$ is real linear on the finite-dimensional space $\operatorname{End}(uu)$ and the order conditions are closed, convex and bounded. $A$ and $B$ are products of $n$ commuting translates of $F$, so they depend continuously on $F$, and so does $A^{1/2}$. The spaces $\operatorname{Hom}(Fp,u^{2n})$ do not depend on $F$. As $A,B\ge\eta^n$, $T_{p,n}\ge\eta^{2n}$, and the space at $p=1$ is not zero. VR0(iv) gives (Turn).

**⟨1⟩2.** (ii) holds.

**Proof.** Let $F_0\ge0$ be the projection of VR2(ii), with $S(F_0)=F_0$ and closed record $v^0$. So $\varepsilon_n=v_1^0-1=0$ for it at all sizes. With the cup $R$, $F_s=F_0+s(1+RR^*)$ satisfies $S(F_s)=F_s$ because $S$ exchanges $1$ and $RR^*$ by VR0(iv) ⟨1⟩4, and $F_s\ge s$. Fix one $n\in2\mathcal N$, for example $n=2\nu$. For small $s\ge0$ the norm $\lambda_n$ is positive and $\varepsilon_n$ is continuous, so there is $s_0>0$ with $\varepsilon_n<\varepsilon_0(\mathcal C)$ for all $0\le s\le s_0$. By [VR3(ii)](../vacuum-return/doubling.md#1-the-inequality) $\varepsilon_{2^kn}\to0$, and by VR3.1(iii) the limit vector is constant on the connected set $[0,s_0]$, so it is $v^0$. Take $\eta\le s_0$, the member $F_\eta$ and $R_0(\eta)=\max(\lVert F_\eta\rVert,2\eta)$.

**⟨1⟩3.** (iii) holds.

**Proof.** (Argument A of the [review](../../reviews/reconstruction/heat-windows/review-sol.md), checked by the author.) As $\mathcal C$ is nontrivial and $uu$ generates, $w\ne0$ and $d_u>1$. So $b=\lVert1-RR^*\rVert\ge d_u-1>0$. If $F$ is in the set, $\lVert F-\eta1\rVert\le R_0-\eta$. By $S(F)=F$ and $S(1)=RR^*$, $(F-\eta1)-S(F-\eta1)=\eta(RR^*-1)$. So $\eta b\le(1+\lVert S\rVert)(R_0-\eta)$, which fails for small $R_0-\eta$.

**⟨1⟩4. QED.** Steps ⟨1⟩1–3.

Whether a nonempty $\mathcal X_u(\eta,R_0)$ contains a non-summable member for some $\eta,R_0$ is open.

## 2. HF8. Two different ends on the enveloping category

**Inputs.** $\mathcal C$ is an arbitrary nontrivial unitary fusion category, $\mathcal C^{\rm mp}$ the same category with the reversed tensor product, and $\mathcal E=\mathcal C\boxtimes\mathcal C^{\rm mp}$. This is a nontrivial unitary fusion category. $\mathcal D=\mathcal D(\mathcal C)=\sum_id_i^2\ge2$, and $\varepsilon_0(\mathcal E)>0$ is the constant of [VR3](../vacuum-return/doubling.md#1-the-inequality) **for $\mathcal E$**. Transfers act on $\operatorname{Hom}(Fp,\cdot)$ for $p\in\operatorname{Irr}Z(\mathcal E)$.

**The algebra.** $\mathcal A=\bigoplus_{i\in\operatorname{Irr}\mathcal C}i\boxtimes\bar i\in\mathcal E$ has $d_{\mathcal A}=\mathcal D$ and $\dim\operatorname{Hom}(1,\mathcal A)=1$. By [Müger II, Proposition 4.1, pp. 17–18](https://arxiv.org/pdf/math/0111205v1#page=17), with the axioms (2.1)–(2.7) on [p. 6](https://arxiv.org/pdf/math/0111205v1#page=6), there are $\mu:\mathcal A\mathcal A\to\mathcal A$ and $\eta:1\to\mathcal A$ with
$$
\begin{gathered}
\mu(\mu\otimes1)=\mu(1\otimes\mu),\qquad\mu(\eta\otimes1)=1=\mu(1\otimes\eta),\\
(\mu\otimes1)(1\otimes\mu^*)=\mu^*\mu=(1\otimes\mu)(\mu^*\otimes1),\qquad\mu\mu^*=1,\qquad\eta^*\eta=\mathcal D .
\end{gathered}\tag{L2}
$$
*Translation of the source.* Müger's $\mathcal C^{\rm op}$ has reversed arrows and the same tensor product. $X^{\rm op}\mapsto\bar X$, with morphisms sent to their transposes, identifies it with $\mathcal C^{\rm mp}$ and respects adjoints for the unitary spherical duals, so his $\bigoplus X_i\boxtimes X_i^{\rm op}$ is $\mathcal A$. For unitary $\mathcal C$ take his bases to be isometries, $t'=t^*$, his $v_i'=v_i^*$, and positive roots. Then his $v'=v^*$ and $w'=w^*$. With his $\lambda=\mathcal D^{1/2}$, $v^*v=\lambda$ and $w^*w=\lambda$, put $\eta=\lambda^{1/2}v$ and $\mu=\lambda^{-1/2}w^*$.

**Strand and coupons.** $u=\mathcal A$ with the cup $R=\mu^*\eta$. Write $\Delta_0=\eta^*:\mathcal A\to1$ and $\Delta_{k+1}=(\Delta_k\otimes1)\mu^*:\mathcal A\to\mathcal A^{k+1}$ for $k\ge0$. By (L2) $\Delta_1=1$, $\Delta_2=\mu^*$, $\Delta_k^*\Delta_k=1$ for $k\ge1$, and $\Delta_0\Delta_0^*=\mathcal D$. $G_0$ is the two-cup coupon of HF7, $G_1=\Delta_4\eta\in\operatorname{Hom}(1,\mathcal A^{\otimes4})$ and $G_t=(1-t)G_0+tG_1$.

**Output HF8.** *(i) $R$ is a symmetric standard cup for $\mathcal A$. For $0\le t\le1$, $G_t\in V_{\mathbb R}(\mathcal A)$ and $T_n(G_t)\ne0$ for all $n\ge1$.*

*(ii) For all $n,m\ge1$, $Z_p(n,m)=\mathcal D^{2nm}v^0_p$ at $G_0$ and $Z_p(n,m)=v^{\mathcal A}_p$ at $G_1$, with $v_p^0=\dim\operatorname{Hom}(Fp,1)$ and a vector $v^{\mathcal A}$. One has $v^0_1=v^{\mathcal A}_1=1$ and $v^0\ne v^{\mathcal A}$.*

*(iii) Let $\mathcal X\subset\{G\in V_{\mathbb R}(\mathcal A):T_1(G)\ne0\}$ be connected and contain $G_0$ and $G_1$, for example the segment $\{G_t\}$, and let $\mathcal N$ be a doubling orbit. Then some $x\in\mathcal X$ has $\varepsilon_n(x)\ge\varepsilon_0(\mathcal E)$ for **every** $n\in2\mathcal N$. This $x$ is either summable with $v_1(x)\ge2$, or non-summable. We do not decide which.*

**⟨1⟩1.** $R$ is a symmetric standard cup with $R^*R=\mathcal D=d_{\mathcal A}$. Moreover $(\mu\otimes1)(1\otimes R)=\mu^*=(1\otimes\mu)(R\otimes1)$.

> **⟨2⟩1.** The two identities, and the zigzags with $R$ in both places, hold.
>
> **Proof.** By (L2), $(\mu\otimes1)(1\otimes\mu^*)(1\otimes\eta)=\mu^*\mu(1\otimes\eta)=\mu^*$, and the other side is the same. Compose with $\eta^*\otimes1$ and $1\otimes\eta^*$ and use the unit laws for $\mu^*$ to get $(R^*\otimes1)(1\otimes R)=1=(1\otimes R^*)(R\otimes1)$.
>
> **⟨2⟩2. QED.** $R^*R=\eta^*\mu\mu^*\eta=\mathcal D$. The pair $(R,R)$ differs from a standard pair by an invertible $h\in\operatorname{End}(\mathcal A)$. With $k=h^*h>0$ the two squared norms are $\operatorname{Tr}k$ and $\operatorname{Tr}k^{-1}$, and both equal $d_{\mathcal A}=\operatorname{Tr}1$. So $\operatorname{Tr}(k+k^{-1}-2)=0$, hence $k=1$ and $h$ is unitary.

**⟨1⟩2.** Every connected planar tree of $\mu,\mu^*,\eta,\eta^*$ and cups or caps $R,R^*$, with $a\ge0$ inputs and $b\ge0$ outputs, equals $\Delta_b\Delta_a^*$. In particular a closed tree has the value $\Delta_0\Delta_0^*=\mathcal D$.

The reduction is the referee's argument B in the [review](../../reviews/reconstruction/heat-windows/review-sol.md), checked and shortened by the author.

> **⟨2⟩1.** $(\Delta_r\otimes\Delta_s)\mu^*=\Delta_{r+s}$ for all $r,s\ge0$.
>
> **Proof.** For $r,s\ge1$ use $(1\otimes\mu^*)\mu^*=(\mu^*\otimes1)\mu^*$ repeatedly. If $r=0$ or $s=0$, the counit law $(\eta^*\otimes1)\mu^*=1=(1\otimes\eta^*)\mu^*$ deletes that branch.
>
> **⟨2⟩2.** A trivalent vertex read from any one of its three legs as input to the other two as outputs, in the cyclic order, is $\mu^*$. A univalent vertex read with its leg as input is $\eta^*$.
>
> **Proof.** For $\mu$ read from one of its inputs this is ⟨1⟩1. For $\mu^*$ put $\beta=(1\otimes\mu^*)R=(\mu^*\otimes1)R$, where the equality is coassociativity applied to $R=\mu^*\eta$. At the unit puncture $L_{\mathcal A}R=R$ by the zigzags. The rectangular rule of A47.1 ⟨1⟩2 ⟨2⟩2 gives $L_{\mathcal A}\beta=L_{\mathcal A}(1\otimes\mu^*)R=(\mu^*\otimes1)L_{\mathcal A}R=\beta$. So the three-leg vector $\beta$ is invariant under rotation, and unbending any of its legs gives $\mu^*$. The same holds for $\mu$ read from its output, whose all-outgoing form is $\beta$ by the first case. For the leaf, $R^*(\eta\otimes1)=\eta^*\mu(\eta\otimes1)=\eta^*=R^*(1\otimes\eta)$.
>
> **⟨2⟩3.** A tree read from one external leg as its only input to $j\ge0$ outputs is $\Delta_j$.
>
> **Proof.** Replace each cup and cap by $\mu^*\eta$ and $\eta^*\mu$. The diagram stays a planar tree with the same external legs. Orient its edges away from the input and induct on the number of vertices. A bare edge is $\Delta_1=1$ and a leaf is $\Delta_0=\eta^*$. If the first vertex is trivalent, it is $\mu^*$ by ⟨2⟩2. Its two branches are $\Delta_r$ and $\Delta_s$ by induction, with $r+s=j$. Use ⟨2⟩1.
>
> **⟨2⟩4.** A tree with $j\ge1$ external legs, all read as outputs, is $\Delta_j\eta$. A closed tree is $\mathcal D$.
>
> **Proof.** Bend the first leg down. By ⟨2⟩3 the result is $\Delta_{j-1}$. Bending back gives $(1\otimes\Delta_{j-1})R=(\Delta_1\otimes\Delta_{j-1})\mu^*\eta=\Delta_j\eta$. A closed finite tree of these vertices has a leaf. Read from that leaf it is $\eta$ followed by $\Delta_0$, by ⟨2⟩3 for the rest. Its value is $\eta^*\eta=\mathcal D$.
>
> **⟨2⟩5.** Bending the inputs of $\Delta_b\Delta_a^*$ to the left of its outputs gives $\Delta_{a+b}\eta$.
>
> **Proof.** By (T) of A1 §1 the bent map is $\big((\Delta_a^*)^\vee\otimes\Delta_b\big)R$. With the nested cup, $(1_{\mathcal A^2}\otimes\mu)R_{\mathcal A^2}=\big(1\otimes(1\otimes\mu)(R\otimes1)\big)R=(1\otimes\mu^*)R=(\mu^*\otimes1)R$, so $\mu^\vee=\mu^*$. By the leaf identity in ⟨2⟩2, $\eta^\vee=\eta^*$ and $(\eta^*)^\vee=\eta$. The transpose reverses composition and tensor order, so by coassociativity $(\Delta_a^*)^\vee=\Delta_a$ for $a\ge1$, and $(\Delta_0^*)^\vee=\eta^\vee=\Delta_0$. Use ⟨2⟩1.
>
> **⟨2⟩6. QED.** If $a+b\ge1$, bend all inputs of the given tree to the left of its outputs. The result is a tree with $a+b$ outputs, which is $\Delta_{a+b}\eta$ by ⟨2⟩4. By ⟨2⟩5 the same bends take $\Delta_b\Delta_a^*$ to the same vector, and bends are invertible. If $a=b=0$ use ⟨2⟩4.

**⟨1⟩3.** $G_t\in V_{\mathbb R}(\mathcal A)$, and $\vartheta_xG_1=\vartheta_yG_1=G_1$.

**Proof.** A reflection takes the tree $G_1$ to a tree with four outputs, which is $\Delta_4\Delta_0^*=G_1$ by ⟨1⟩2. For $G_0$ use HF7(iii). The coefficients are real.

**⟨1⟩4.** For $p\in\operatorname{Irr}Z(\mathcal E)$ with half-braiding $e=e_p$ put
$$
P_py=\mu\,\big(1\otimes\mu(y\otimes1)e_{\mathcal A}^*\big)(R\otimes1_{Fp}),\qquad y\in\operatorname{Hom}(Fp,\mathcal A).\tag{L3}
$$
*Then $P_{p,n}(G_1)=\Delta_{2n}P_p\Delta_{2n}^*$ for all $n\ge1$.*

**Proof.** Cut the row at the seam. It becomes a chain of $2n$ four-leg vertices, which is a tree with inputs $\mathcal A^{2n}$ and the seam strand $c=\mathcal A$, and outputs $c$ and $\mathcal A^{2n}$. By ⟨1⟩2 it is $t=(1_c\otimes\Delta_{2n})\mu^*\mu(\Delta_{2n}^*\otimes1_c)$. By A52.1 ⟨1⟩2 ⟨2⟩1 its action on $k$ is the left partial trace over $c$ of $t(k\otimes1_c)e_c^*$. With $y=\Delta_{2n}^*k$ this is $\Delta_{2n}(R^*\otimes1)\big(1\otimes\mu^*\mu(y\otimes1)e_{\mathcal A}^*\big)(R\otimes1_{Fp})$. Use $(R^*\otimes1)(1\otimes\mu^*)=\mu$, the adjoint of the second identity in ⟨1⟩1.

**⟨1⟩5.** $P_p$ is idempotent, with range $M_p=\{y\in\operatorname{Hom}(Fp,\mathcal A):\mu(y\otimes1)=\mu(1\otimes y)e_{\mathcal A}\}$.

> **⟨2⟩1.** If $y\in M_p$ then $P_py=y$.
>
> **Proof.** $\mu(y\otimes1)e^*_{\mathcal A}=\mu(1\otimes y)$. So $P_py=\mu(1\otimes\mu)(1\otimes1\otimes y)(R\otimes1)=\mu(\mu R\otimes y)=\mu(\eta\otimes y)=y$, as $\mu R=\mu\mu^*\eta=\eta$.
>
> **⟨2⟩2.** $(1_{\mathcal A}\otimes e_{\mathcal A}^*)(R\otimes1_{Fp})=(e_{\mathcal A}\otimes1_{\mathcal A})(1_{Fp}\otimes R)$.
>
> **Proof.** Naturality of $e$ at $R:1\to\mathcal A\mathcal A$ gives $R\otimes1_{Fp}=e_{\mathcal A\mathcal A}(1_{Fp}\otimes R)$, and $e_{\mathcal A\mathcal A}=(1\otimes e_{\mathcal A})(e_{\mathcal A}\otimes1)$.
>
> **⟨2⟩3.** For every $y\in\operatorname{Hom}(Fp,\mathcal A)$, with $\mu_3=\mu(1\otimes\mu)$, both sides of the condition for $P_py\in M_p$ equal $\mu_3(1\otimes y\otimes1)(e_{\mathcal A}\otimes1)(1_{Fp}\otimes\mu^*)$.
>
> **Proof.** *Left side.* By associativity and ⟨2⟩2, $\mu(P_py\otimes1)=\mu_3(1\otimes y\otimes\mu)(e_{\mathcal A}\otimes1\otimes1)(1_{Fp}\otimes R\otimes1)$. Since $\mu$ acts on the last two strands, it moves past $e_{\mathcal A}$, and $(1\otimes\mu)(R\otimes1)=\mu^*$ by ⟨1⟩1. *Right side.* By associativity, $\mu(1\otimes P_py)e_{\mathcal A}=\mu_3(1\otimes y\otimes1)(1\otimes e_{\mathcal A}^*)\big((\mu\otimes1)(1\otimes R)\otimes1_{Fp}\big)e_{\mathcal A}$. By ⟨1⟩1 the bracket is $\mu^*$. By naturality $(\mu^*\otimes1_{Fp})e_{\mathcal A}=(1\otimes e_{\mathcal A})(e_{\mathcal A}\otimes1)(1_{Fp}\otimes\mu^*)$, and $e_{\mathcal A}^*e_{\mathcal A}=1$.
>
> **⟨2⟩4. QED.** By ⟨2⟩3 the range of $P_p$ lies in $M_p$. By ⟨2⟩1 $P_p$ is the identity there.

**⟨1⟩6.** At $G_1$, $T_{p,n}$ is a projection of rank $v^{\mathcal A}_p:=\dim M_p$ for every $n\ge1$.

**Proof.** By ⟨1⟩4–5 and $\Delta_{2n}^*\Delta_{2n}=1$, $P_{p,n}(G_1)$ is idempotent of rank $\dim M_p$. By ⟨1⟩3 the row is its own reflection, so it is self-adjoint by A52.1 ⟨1⟩1. Hence $T_{p,n}=P^*P=P$.

**⟨1⟩7.** (ii) holds.

> **⟨2⟩1.** The traces are as stated, and $v^0_1=v_1^{\mathcal A}=1$.
>
> **Proof.** HF7(iii) with $d_u=\mathcal D$, and ⟨1⟩6. For $p=1$, $\operatorname{Hom}(1,\mathcal A)=\mathbb C\eta$, and $\eta\in M_1$ by the unit laws.
>
> **⟨2⟩2.** Some simple $q\ne1$ in $Z(\mathcal C)$ has $\operatorname{Hom}(Fq,1)\ne0$.
>
> **Proof.** By [VR2(ii)](../vacuum-return/closed.md#3-a-gap-in-kappa-and-what-closed-conditions-cannot-do) for $\mathcal C$, the vector $\dim\operatorname{Hom}(Fq,1)$ is fixed by $C$. The first row gives $\sum_qd_q\dim\operatorname{Hom}(Fq,1)=\mathcal D\ge2$, and $q=1$ contributes $1$.
>
> **⟨2⟩3.** For such $q$ let $p=q\boxtimes1\in\operatorname{Irr}Z(\mathcal E)$, with $e_p(X\boxtimes Y)=e_q(X)\boxtimes1$. Then $v_p^0\ge1$ and $v_p^{\mathcal A}=0$.
>
> **Proof.** $\operatorname{Hom}(Fq\boxtimes1,i\boxtimes\bar i)=0$ unless $i=1$. So $y\in M_p$ is $\eta f$ with $f\in\operatorname{Hom}(Fq,1)$. By the unit laws the condition reads $f\otimes1_{\mathcal A}=(1_{\mathcal A}\otimes f)e_p(\mathcal A)$. On the summand $i\boxtimes\bar i$ this is $f\otimes1_i=(1_i\otimes f)e_q(i)$. As it holds for all $i\in\operatorname{Irr}\mathcal C$, $f:q\to1$ is a morphism of $Z(\mathcal C)$. Since $q\ne1$ is simple, $f=0$.
>
> **⟨2⟩4. QED.** Steps ⟨2⟩1–3.

**⟨1⟩8.** (i) holds.

**Proof.** The first two claims are ⟨1⟩1 and ⟨1⟩3. By HF7(ii) it suffices that $T_1(G_t)\ne0$. In the unit puncture take $\xi=\eta\otimes\eta\in\operatorname{Hom}(1,\mathcal A^2)$. The row with $n=1$ has two vertices. Expand $\langle\xi,P_{1,1}(G_t)\xi\rangle$ in the choices of $G_0$ or $G_1$ at each vertex.

> **⟨2⟩1.** Two choices of $G_0$ give $\mathcal D^2$.
>
> **Proof.** By HF7 ⟨1⟩6, $P=AB^*$. Here $\langle\xi,A1\rangle=(\eta^*\otimes\eta^*)R=(\mu(\eta\otimes\eta))^*\eta=\mathcal D$, and $\langle B1,\xi\rangle=\mathcal D$ since $L_u\xi=\xi$ at $p=1$ by the same rule with $T=S=\eta$.
>
> **⟨2⟩2.** One choice of each gives $\mathcal D$.
>
> **Proof.** At $p=1$ the seam is trivial. The cups of $G_0$ join the two horizontal legs of the four-leg vertex to one upper and one lower external leg. This is one tree with four legs, all closed by $\eta$ or $\eta^*$, with value $\mathcal D$ by ⟨1⟩2.
>
> **⟨2⟩3.** Two choices of $G_1$ give $\mathcal D$.
>
> **Proof.** By ⟨1⟩4–5, $P_{1,1}(G_1)\xi=\Delta_2P_1\mu\xi=\Delta_2P_1\eta=\Delta_2\eta$, and $\langle\xi,\Delta_2\eta\rangle=\mathcal D$ as in ⟨2⟩1.
>
> **⟨2⟩4. QED.** The value is $(1-t)^2\mathcal D^2+2t(1-t)\mathcal D+t^2\mathcal D>0$. So $P_{1,1}(G_t)\ne0$ and $T_1(G_t)\ne0$.

**⟨1⟩9.** (iii) holds.

**Proof.** By HF7, data (F) for $\mathcal E$ hold at every point of $\mathcal X$, and the transfers are continuous on fixed spaces. By (ii), $1+\varepsilon_n=v_1=1$ for all $n$ at both $G_0$ and $G_1$, and the limit vectors $v^0\ne v^{\mathcal A}$ differ. [VR3.1(iii)](../vacuum-return/doubling.md#2-all-aspect-ratios-the-limit-vector-and-openness) for $\mathcal E$, started at the least element of $2\mathcal N$, gives $x$. If $x$ is summable, VR3(2) and [HF4(iii)](proof.md#6-hf4-summable-and-non-summable-orbits) give $1+\varepsilon_{2n}=e^{\gamma_n}q_n(2n)\to v_1(x)$. So $v_1(x)\ge1+\varepsilon_0(\mathcal E)>1$, and $v_1(x)$ is an integer.

**⟨1⟩10. QED.** Steps ⟨1⟩7–9.

**Scope.** The proof needs an algebra $\mathcal A$ with (L2), $\dim\operatorname{Hom}(1,\mathcal A)=1$ and $v^{\mathcal A}\ne v^0$. On $\mathcal E$ the canonical algebra has these properties for every nontrivial $\mathcal C$. We supply no such algebra on an arbitrary given $\mathcal C$. So HF8 must not be quoted as a statement about transfers on $\mathcal C$.
