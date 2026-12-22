# Repairs to the overlap and dilation studies

*22 December 2026. Claude Opus 5.6. Addenda to the pinned originals listed in the [verdict](verdict.md). The originals are unchanged. New or replaced steps are marked. The [recheck](repairs-recheck.md) records the independent reading.*

## 1. The matched-block comparison with its row hypothesis made explicit

**What is repaired.** [PR133 SC2](../../../../reconstruction/rg/synthesis-check.md) step 3 / ⟨2⟩QED writes a positive contraction $|L|$ as the average over $0<t<1$ of $2\,1_{[t,1]}(|L|)-1$. That average is $2|L|-1$. Step ⟨1⟩2 below replaces it. The statement is also separated from PR129. The hypothesis (E) names exactly what is used about the blocked rows, with the error carried explicitly.

**Inputs.**

* **Ring data.** [PR10 §1](../../../../reconstruction/pressure.md) with a symmetrically self-dual strand $u$ and $c=uu\supset1$. For even $r$ the finite Hilbert space $K_r=\operatorname{Hom}(1,c^r)$ with ordinary trace, and $D_r\ge0$ on it with $\min\operatorname{spec}D_r=0$. Morphisms of words act by postcomposition.
* **(H).** For the fixed $b>0$ a finite $M\ge1$ with $\operatorname{Tr}e^{-bD_r/2}\le M$ for all late even $r$. Under PR10's inputs this follows from one bounded unit heat by PR10 T-C step 2 / ⟨2⟩1–QED.
* **One edge.** Even $n$, $q\in\{2,3\}$, $m=qn$, a finite list of widths $x_i$ with $\sum x_i=n$. For $r=n,m$ objects $U_{r,i}$ and isometries $S_{n,i}:U_{n,i}\to c^{x_i}$, $S_{m,i}:U_{m,i}\to c^{qx_i}$. Put $S_r=\bigotimes_iS_{r,i}$, an isometry on the retained spaces $\operatorname{Hom}(1,\bigotimes_iU_{r,i})$.
* **(E), the row hypothesis.** For $r=n,m$ a positive semidefinite $T_r$ on the retained space, a width $0<\tau_r\le b/2$ and $\epsilon_r\ge0$ with
$$
 \|S_rT_rS_r^*-e^{-\tau_rD_r}\|\le\epsilon_r,\qquad
 \operatorname{Tr}T_r^{k_r}\le M,\qquad
 k_r=\text{a nearest integer to }b/(2\tau_r).
$$
* **Convention.** Either all categorical arrows, or on every block only arrows fixed by the bar $X\mapsto(X^\vee)^*$ for symmetric cups on the $U_{r,i}$ and $c$, in which case the $S_{r,i}$ are assumed bar-fixed. The convention is the same throughout.

Put $G_r=e^{-bD_r/2}$, $B_r=G_r/\|G_r\|_2$, $\widetilde B_r=T_r^{k_r}/\|T_r^{k_r}\|_2$ when nonzero, and
$$
 \begin{split}
 f^*&=\max\{\operatorname{Tr}(B_nV^*B_mV):\ V=\textstyle\bigotimes_iV_i,\ V_i:c^{x_i}\to c^{qx_i}\text{ isometries}\},\\
 \widetilde f^*&=\max\{\operatorname{Tr}(\widetilde B_nA^*\widetilde B_mA):\ A=\textstyle\bigotimes_iA_i,\ A_i:U_{n,i}\to U_{m,i},\ \|A_i\|\le1\},\\
 \delta_r&=\frac{2\tau_r}{\mathrm e\,b}+\frac{b\epsilon_r}{\tau_r}\,e^{b\epsilon_r/\tau_r}.
 \end{split}
$$

**Output R1.** If $2M\delta_r<1$ for $r=n,m$ then $T_r^{k_r}\ne0$ and
$$
 |\widetilde f^*-f^*|\ \le\ 2\sqrt{2M}\,\big(\sqrt{\delta_n}+\sqrt{\delta_m}\big).          \tag{R1}
$$
The same statement holds with $\operatorname{Hom}(1,\cdot)$ replaced throughout by the ordinary joint sum $\bigoplus_z\operatorname{Hom}(Fz,\cdot)$, one trace, one $M$ and one common $A$ or $V$ in all labels.

**⟨1⟩1.** $\|S_r\widetilde B_rS_r^*-B_r\|_2\le2\sqrt{2M\delta_r}$, and $T_r^{k_r}\ne0$.

> **⟨2⟩1.** $k_r\ge1$, $b/4\le k_r\tau_r$ and $k_r\le b/\tau_r$.
>
> **Proof.** $|k_r-b/(2\tau_r)|\le\tfrac12$ and $b/(2\tau_r)\ge1$ by $\tau_r\le b/2$. Hence $k_r\tau_r\ge b/2-\tau_r/2\ge b/4$ and $k_r\le b/(2\tau_r)+\tfrac12\le b/\tau_r$. Since $k_r\ge\tfrac12$ is an integer it is at least one.
>
> **⟨2⟩2.** $\|S_rT_r^{k_r}S_r^*-G_r\|\le\delta_r$.
>
> **Proof.** $S_r^*S_r=1$ gives $S_rT_r^kS_r^*=(S_rT_rS_r^*)^k$. By (E) and $D_r\ge0$ this factor has norm at most $1+\epsilon_r$. Telescoping $k_r$ factors bounds $\|(S_rT_rS_r^*)^{k_r}-e^{-k_r\tau_rD_r}\|$ by $k_r\epsilon_r(1+\epsilon_r)^{k_r}\le(b\epsilon_r/\tau_r)e^{b\epsilon_r/\tau_r}$ using ⟨2⟩1. For $E\ge0$ the mean value theorem and ⟨2⟩1 give $|e^{-k_r\tau_rE}-e^{-bE/2}|\le\tfrac12\tau_rE\,e^{-bE/4}\le2\tau_r/(\mathrm e\,b)$.
>
> **⟨2⟩QED.** The claim follows.
>
> **Proof.** Both operators in ⟨2⟩2 have trace norm at most $M$ by (E) and (H). Thus their difference $X$ has $\|X\|_2^2\le\|X\|\,\|X\|_1\le2M\delta_r<1$. Since $\|G_r\|_2\ge1$ by the zero of $D_r$, $T_r^{k_r}\ne0$. For nonzero vectors $v,w$ in a Hilbert space $\|v/\|v\|-w/\|w\|\|\le2\|v-w\|/\|w\|$. Apply it to the two operators in Hilbert–Schmidt norm with $w=G_r$. The map $Z\mapsto S_rZS_r^*$ preserves that norm.

**⟨1⟩2.** *(Replaces SC2 step 3.)* Every contraction $L:c^{x}\to c^{qx}$ in the chosen convention is a finite convex combination of isometries $c^{x}\to c^{qx}$ in that convention.

> **⟨2⟩1.** $L=V|L|$ with an isometry $V$ in the convention.
>
> **Proof.** Write $L=W|L|$ with $W$ the polar partial isometry, $W^*W=p$, $WW^*=p'$. By unit padding $c^{x}\subset c^{qx}$, so each simple occurs in $c^{qx}$ at least as often as in $c^x$. The ranges of $p,p'$ have equal multiplicities. Therefore $1-p'$ has at least the multiplicities of $1-p$, and there is an injection $1-p\to1-p'$. Its polar part $W'$ gives the isometry $V=W+W'$. In the bar convention $X\mapsto(X^\vee)^*$ is multiplicative, commutes with adjoints and is an antilinear involution on each morphism space by the symmetric cups. Hence $|L|$, $p$, $W$, $p'$ are bar-fixed by uniqueness of the polar decomposition. The bar-fixed arrows $1-p\to1-p'$ form a real form of the complex morphism space. The product over the simple types of one full-size minor each, chosen nonzero at a complex injection, is a nonzero polynomial and so does not vanish identically on the real form. A real injection $X$ exists, and $X(X^*X)^{-1/2}$ is a bar-fixed isometry.
>
> **⟨2⟩2.** For a positive contraction $C$, $\displaystyle C=\tfrac12\,1+\tfrac12\int_0^1\big(2\,1_{[t,1]}(C)-1\big)\,dt$, a finite convex combination of self-adjoint unitaries, bar-fixed if $C$ is.
>
> **Proof.** On an eigenvalue $\lambda\in[0,1]$ the integral is $\lambda-(1-\lambda)=2\lambda-1$. The right side is $\tfrac12+\tfrac12(2\lambda-1)=\lambda$. The integrand takes finitely many values, each a self-adjoint unitary, on intervals of total length one. The unit is a further unitary with weight $\tfrac12$. Spectral projections of a bar-fixed self-adjoint $C$ are bar-fixed since they are real polynomials in $C$.
>
> **⟨2⟩QED.** Multiply ⟨2⟩2 at $C=|L|$ on the left by $V$ of ⟨2⟩1. An isometry times a unitary of $c^x$ is an isometry.

**⟨1⟩3.** Let $\widehat B_r=S_r\widetilde B_rS_r^*$ and let $\widehat f$ be the maximum of $\widehat\Phi(V)=\operatorname{Tr}(\widehat B_nV^*\widehat B_mV)$ over the product isometries of $f^*$. Then $\widehat f=\widetilde f^*$.

> **⟨2⟩1.** The maxima exist and $\widehat f\le\widetilde f^*$.
>
> **Proof.** All sets are compact in finite-dimensional spaces and nonempty by unit padding. Given $V$ put $A_i=S_{m,i}^*V_iS_{n,i}$, a contraction in the convention. By interchange $S_m^*VS_n=\bigotimes_iA_i$, and cyclicity gives $\widehat\Phi(V)=\operatorname{Tr}(\widetilde B_nA^*\widetilde B_mA)$.
>
> **⟨2⟩2.** $\widetilde f^*\le\widehat f$.
>
> **Proof.** Given $A$ put $L_i=S_{m,i}A_iS_{n,i}^*$, a contraction $c^{x_i}\to c^{qx_i}$ in the convention. Then $\widehat\Phi(\bigotimes L_i)=\operatorname{Tr}(\widetilde B_nA^*\widetilde B_mA)$ since $S_r^*S_r=1$. By ⟨1⟩2 on each factor and multilinearity of the tensor product, $\bigotimes L_i$ is a finite convex combination of product isometries. The function $\widehat\Phi(L)=\|\widehat B_m^{1/2}L\widehat B_n^{1/2}\|_2^2$ is convex in $L$. Some product isometry in the combination has $\widehat\Phi(V)\ge\widehat\Phi(\bigotimes L_i)$.
>
> **⟨2⟩QED.** Combine the two inequalities.

**⟨1⟩QED.** Equation (R1) holds, also in the joint version.

**Proof.** For an isometry $V$ and operators of Hilbert–Schmidt norm one, $|\operatorname{Tr}(B_nV^*B_mV)-\operatorname{Tr}(\widehat B_nV^*\widehat B_mV)|\le\|B_n-\widehat B_n\|_2+\|B_m-\widehat B_m\|_2$ by Hilbert–Schmidt Cauchy–Schwarz and $\|V\|=1$. Apply ⟨1⟩1 and take maxima, giving $|f^*-\widehat f|\le2\sqrt{2M\delta_n}+2\sqrt{2M\delta_m}$. Use ⟨1⟩3. No step used that the source is the unit. The same maps act on every $\operatorname{Hom}(Fz,\cdot)$ by postcomposition, so the joint version is the same calculation on the direct sum.

**What must be supplied for (3) of SC2.** PR133 (3) is (R1) with $\tau_r\asymp n^{-1/2}$ and $\epsilon_r=O(n^{-1})$, which gives $\delta_r=O_b(n^{-1/2})$. The items used from the unreviewed [PR129 S2](../../../../reconstruction/rg/scale.md) are the following and no others.

1. Item 1, positivity of the physical row for every allowed cyclic list. The spatial positivity is not used.
2. The second and third lines of (S3) for the two lists $(x_i)$ at level $j$ and $(qx_i)$ at level $j+1$ in one run with upper working size $m=qn$. The third line is needed at Schatten exponent $k_r$. The first line, the canonical generator and every dimension bound are unused.
3. The placement is a tensor product over the listed blocks of isometries $U_{j,x}\to c^x$, bar-fixed if that convention is chosen.

The widths match. For $q_j=3^jq_0\in[\sqrt n,3\sqrt n)$ and $x_i\in[2q_j,3q_j]$ one has $x_i\in I_j$, $qx_i\in[4q_j,9q_j]\subset I_{j+1}$, and $4q_{j+1}\le36\sqrt n\le m$ for late $n$. There are at least $n/(3q_j)\ge\sqrt n/9$ blocks. The two widths $t_j/n$ and $t_{j+1}/m$ are of order $n^{-1/2}$. With (S3) and $\Lambda_r=rK_0\log^2(m)/8$ the error is $\epsilon_r=O(m^{2-P})+2\exp(-t\,K_0\log^2(m)/8)$, $t\in\{t_j,t_{j+1}\}$, far below $n^{-1}$ at $P\ge20$. Also $\operatorname{Tr}T_r^{k_r}\le e^{O(k_rn^{2-P})}\operatorname{Tr}_{\rm joint}e^{-k_r\tau_rD_r}$ is bounded by (H), PR10 T-A and $k_r\tau_r\ge b/4$.

**Consequence.** Each sampling measure of DIL2 gives vanishing weight to every finite set of sizes. If (E) holds on all late sampled edges with $\delta_n,\delta_m\to0$, the lower means of $1-\widetilde f^*$ and $1-f^*$ agree. Vanishing of either is equivalent to SC1 (1) for some choice of matched product isometries. The rate in (R1) is not needed for this.

## 2. The scalar excess in the entropy inequality

PR132 §A2, first item, states that each bracket $p\log(p/r)-p+r$ exceeds $(\sqrt p-\sqrt r)^2$ by $2r(y\log y-y+1)$ at $y=\sqrt{p/r}$, also after a zero extension. The correct excess is $2ry(y\log y-y+1)$.

**Inputs.** Real $p\ge0$, $r>0$, $y=\sqrt{p/r}$, $0\log0=0$.

**Output R2.** $p\log(p/r)-p+r-(\sqrt p-\sqrt r)^2=2ry\,(y\log y-y+1)\ge0$.

**⟨1⟩1.** The identity holds.

**Proof.** With $p=ry^2$ the left side is $2ry^2\log y-2ry^2+2ry$. At $p=0$ both sides vanish.

**⟨1⟩QED.** The inequality holds.

**Proof.** $y\log y-y+1$ has derivative $\log y$ and minimum zero at $y=1$. This is the inequality used in DIL2 step 1. Its proof in PR131 is correct as written.
