# Does neutral coexistence give a fixed local field with a kink in the pressure?

*PR178, outputs PK0–PK5, by GPT-6.3 Astra, with Lemmas R1, R2 and S1 by Claude Opus 5.6 · 23 December 2026. Edited by Claude Opus 5.6. [Guide and scope](README.md) · [Sources, changes and reviews](../../reviews/reconstruction/pressure-kink/provenance.md)*

**Question.** Let a positive local face equal its own quarter turn. Suppose its transfers have several nearly degenerate levels at the top of the unit puncture and an unscaled gap above them. Is there one fixed local field that sees this in the bulk?

**Answer.** Yes, under the exponential estimates (Cluster) below, which [PR173 FR4](../finite-collapse/squares.md#3-equivalence-and-the-separation-of-levels) proves for a summable rule. With at least two limiting unit vacua there are a fixed finite block and a fixed self-mirror positive contraction $a$ on its middle half. Insert $e^{ta}$ once in every block. The pressure per block then has different one-sided derivatives at $t=0$. After blocking, the field varies one face of a pair on the two sublattices. For $t\ne0$ the two faces differ, so the rule is not one face equal to its own quarter turn.

**Mechanism.** In the turned reading a marked strip is one operator of bounded norm, and an empty strip of comparable width is almost the projection onto the cluster. So traces with marks agree on rings of $n$ and $2n$ cells, and they do not depend on the distance of the marks. A half-ring projection that separates two positive vectors of the cluster at **one** size therefore separates two states at all later sizes. A variational bound turns the two expectations into two lines of support of the pressure.

## 1. Inputs

**Data (L).** $\mathcal C$ is a nontrivial unitary fusion category, $\mathcal D=\sum_id_i^2>1$. $u=\bar u$ has a symmetric standard cup $R$, and $Y=uu$ generates and contains the unit. $F\in\operatorname{End}(uu)$, $F\ge0$, $S(F)=F$, with $S$ the quarter turn. For a simple $p\in Z(\mathcal C)$ let $a_p$ be its underlying object and $d_p$ its dimension. For even $n\ge4$, $K_{p,n}=\operatorname{Hom}(a_p,Y^n)$ and $T_{p,n}=A^{1/2}BA^{1/2}\ge0$ is the transfer of [PR151 VR0(iv)](../vacuum-return/closed.md#1-families-of-transfers). $A$ is the product of $F$ on the pairs inside the cells and $B$ that on the pairs across cells, including the seam. Assume $T_n=\bigoplus_pT_{p,n}\ne0$ at every even $n\ge4$. By [PR160 U0](../intermediate-sizes/progression.md#3-nonvanishing-at-every-size) one such size suffices.

**Notation.** $\lambda_n=\|T_n\|=\|T_{1,n}\|$, $\Lambda_n=\log\lambda_n$, $f=\lim_n\Lambda_n/n$ and $\kappa_n=n(\Lambda_n-fn)\ge0$ over even $n$. Put $\widehat T_{p,n}=e^{-fn}T_{p,n}$. $\operatorname{Tr}$ is the ordinary trace of an operator on a space $K$, and $\operatorname{tr}$ the spherical trace of a morphism. $0^t=0$ for real $t>0$. The transpose $\vee$ of a word uses the nested cups.

**Hypothesis (Cluster).** *There are $c_0,C_0>0$, an even $n_*\ge4$ and integers $v_p\ge0$ such that for every even $n\ge n_*$ and every $p$:*

- *exactly $v_p$ eigenvalues $\mu$ of $T_{p,n}$, with multiplicity, satisfy $0\le n\log(\lambda_n/\mu)\le C_0e^{-c_0n}$, and all others, a kernel included, satisfy $\mu/\lambda_n\le e^{-c_0}$;*
- *$0\le\kappa_n\le C_0e^{-c_0n}$;*
- *for each $s>0$, $\operatorname{Tr}(T_{p,n}/\lambda_n)^{sn}$ is bounded over these $n$.*

*In addition $r=v_1\ge2$. Enlarge $n_*$ so that $C_0e^{-c_0n_*}<\log2<c_0n_*$.*

**Source of (Cluster).** Let $\sum n(2\Lambda_n-\Lambda_{2n})<\infty$ over one doubling orbit of even sizes at least four. This is *summable* in [PR162 HF4](../heat-windows/proof.md#6-hf4-summable-and-non-summable-orbits). (L) gives data (F) on the full progression of even $n\ge4$, so PR173 FR4 gives the three estimates, the last one by its (6) on $[s,2s]$. The condition $v_1\ge2$ is a further hypothesis. The proofs below use the three estimates only, and not the finite test that proves them. The relation $v=Cv$ of FR4 is not used.

**Cluster projections.** $P_{p,n}$ is the spectral projection of $T_{p,n}$ for $(\mu/\lambda_n)^n>\frac12$, and $P_n=P_{1,n}$. For $n\ge n_*$ it has rank $v_p$ and belongs to the eigenvalues of the first kind.

| Imported result | Statement used |
|---|---|
| [A1, A2](../../annulus-lattice.md#2-results) | Recuts, shifts and translates of words. The unit puncture has no twist on a full turn. |
| [A24 §1](../../turned-strip.md#1-the-cut), [PR20 §1 step 4](../cut-bonds.md#1-a-fixed-interaction) | $S(X)^*=S^{-1}(X^*)$ and $S^2(X)=X^\vee$. So $F^\vee=F$, and $(F^{1/2})^\vee=F^{1/2}$ since $\vee$ is a star-preserving anti-automorphism. |
| [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace) with ⟨1⟩1, [PR10 §1](../pressure.md#1-bonds-measurements-and-the-spatial-transfer) | The turned trace vector of a torus diagram with arbitrary coupons is $C$ times the original one. The unit rows of $C$ and $C^{-1}$ are $d_p/\mathcal D$. The adjoint of the operator of a band is that of the reflected band with adjoint coupons. |
| [VR0(ii), (iv)](../vacuum-return/closed.md#1-families-of-transfers) | $\lambda_n$ is an eigenvalue of $T_{1,n}$. Exact turn of the unmarked trace at all pairs of even sizes at least four. |
| [PR160 B(ii)](../intermediate-sizes/progression.md#1-inputs-and-a-convex-bulk-term) | $f$ exists and is finite, and $\kappa_n\ge0$. |
| [PR159.4](../moving-witness/simplicity.md#1-the-top-at-one-size) ⟨1⟩1 ⟨2⟩1–3 | The half-ring form of $T_{1,n}$. These substeps use only $F\ge0$ and $S(F)=F$, as [PR172 §1](../neutral-response/proof.md#1-inputs) records. |
| [PR125 S4](../rg/spatial.md#4-the-square-recursion-and-its-actual-cylinder) ⟨1⟩1–3 | The diamond. Used in Lemma R1 and PK5 only. |

**Constants.** In a bound $O(e^{-cn})$ the constant $c>0$ may decrease and the prefactor may increase from one occurrence to the next. They depend on the face, through (Cluster), and on fixed aspect intervals. They **never** depend on a tested contraction or on its placement in the stated range. They are chosen to cover also the finitely many even sizes $4\le n<n_*$, where every quantity below is bounded uniformly in the contraction and its placement.

## 2. PK0. Powers of the transfer near the cluster

**Output PK0.** *Assume (L) and the three estimates of (Cluster). Let $0<s_0<s_1<\infty$. For all even $n\ge4$, all $p$ and all real $t$ with $s_0n\le t\le s_1n$,*
$$
 \|\widehat T_{p,n}^{\,t}-P_{p,n}\|_1=O(e^{-cn}).
 \tag{1}
$$
*The same holds for $\check T_{p,n}=B^{1/2}AB^{1/2}$, normalised in the same way, with its own spectral projection $\check P_{p,n}$.*

**⟨1⟩1.** For $n\ge n_*$, $\|\widehat T_{p,n}^{\,t}P_{p,n}-P_{p,n}\|_1=O(e^{-cn})$.

**Proof.** On an eigenvector of $P_{p,n}$ with $E=n\log(\lambda_n/\mu)$ the logarithm of the eigenvalue of $\widehat T_{p,n}^{\,t}$ is $(t/n)(\kappa_n-E)$. Its modulus is at most $s_1C_0e^{-c_0n}$. The rank is $v_p$.

**⟨1⟩2.** For $n\ge n_*$, $\|\widehat T_{p,n}^{\,t}(1-P_{p,n})\|_1=O(e^{-cn})$.

**Proof.** For the other eigenvalues split off half the time. As $t\ge s_0n$, $(\mu/\lambda_n)^t\le e^{-c_0s_0n/2}(\mu/\lambda_n)^{s_0n/2}$. The sum of the last factors is bounded by (Cluster). The remaining scalar $e^{t\kappa_n/n}$ is at most $e^{s_1\kappa_n}$ and is bounded.

**⟨1⟩3.** The same two bounds hold for $\check T_{p,n}$ and $\check P_{p,n}$.

**Proof.** $T_{p,n}$ and $\check T_{p,n}$ are $X^*X$ and $XX^*$ with $X=B^{1/2}A^{1/2}$. So they have the same nonzero eigenvalues with multiplicity, and ⟨1⟩1 and ⟨1⟩2 use nothing else.

**⟨1⟩4. QED.**

**Proof.** Add the two bounds. The sizes $n<n_*$ enter the constants.

## 3. PK1. Turning a marked strip

**Setting.** Assume (L). Take a torus of $n$ cells and $h$ periods, both even and at least four, that is a trace of $T_{1,n}^h$ with insertions. Marks are inserted at period boundaries, between the two adjacent half-layers $A^{1/2}$. A mark on $j$ consecutive cells is a contraction in $\operatorname{End}(Y^j)$. A *strip* of $k$ cells may carry several marks at different times, each supported inside its $k$ cells. The *mirror* of a strip is its reflection in space with the time order kept and with $x$ replaced by $(x^*)^\vee$. For Hermitian $x$ this is $x^\vee$. The empty strip has no marks.

In the turned reading the $h$ gates on one cell boundary form a layer on the turned ring of $h$ cells, and the $h$ gates inside one cell form the other one. $\check T_{p,h}$ is the positive sandwich that begins and ends with half of the first layer. It is one of the two sandwiches of PK0 at size $h$.

**Output PK1.** *Each strip of $k$ cells has operators $\Theta_{p,h}$ on the turned spaces $K_{p,h}$, which do not depend on the rest of the torus. The trace over the unit puncture of the diagram on consecutive strips that fill the ring is*
$$
 \sum_p\frac{d_p}{\mathcal D}\operatorname{Tr}\prod_{\rm strips}\Theta_{p,h}
$$
*in spatial order. The mirror strip has the operator $\Theta_{p,h}^*$. The empty strip has $\Theta_{p,h}=\check T_{p,h}^{\,k}\ge0$. Every strip of $k$ cells satisfies*
$$
 \|\Theta_{p,h}\|\le\lambda_h^k .
 \tag{2}
$$
*Hence $\widehat\Theta_{p,h}=e^{-fkh}\Theta_{p,h}$ has norm at most $e^{k\kappa_h/h}$. In a trace on $n$ cells and $h$ periods multiplied by $e^{-fnh}$, every strip may be replaced by its $\widehat\Theta_{p,h}$.*

**⟨1⟩1.** The trace formula, the formula for the empty strip and the rule for the mirror hold.

> **⟨2⟩1.** The trace formula holds.
>
> **Proof.** Cut along the vertical lines through the cell boundaries between the strips. Such a line meets no mark and no factor $A^{1/2}$. It meets only the $h$ gates of $B$ on that boundary. In the turned reading each of them is $S(F)=F=F^{1/2}F^{1/2}$. Put the line between the two square roots, by the same choice at every cut. The seam of the turned ring is one horizontal line between two adjacent rows, the same for all strips. It meets no mark, since the marks sit at the centres of $A$ rows. By A52.1 composition across the cuts is the spatial concatenation, and the unit row of $C^{-1}$ gives the weights.
>
> **⟨2⟩2.** The empty strip has the operator $\check T_{p,h}^{\,k}$.
>
> **Proof.** Between successive periods $A^{1/2}A^{1/2}=A$. So the strip has $k$ columns from the insides of its cells, $k-1$ full columns from the boundaries between them, and one half column at each end. This is $k$ periods of the sandwich.
>
> **⟨2⟩3.** The mirror strip has the operator $\Theta_{p,h}^*$.
>
> **Proof.** Reflection in a line through a cell boundary reverses the order of composition after the turn and takes adjoints of the coupons, with all returning legs bent by the same cup, by A52.1 ⟨1⟩1. It keeps the time of each mark and turns $x$ into $(x^*)^\vee$. The unmarked checkerboard and its square roots are unchanged since $F=F^*=F^\vee$. This is the geometry of [PR10 T-A](../pressure.md#1-bonds-measurements-and-the-spatial-transfer) ⟨1⟩2 and of A52.2 ⟨1⟩3.
>
> **⟨2⟩4. QED.**
>
> **Proof.** Steps ⟨2⟩1, ⟨2⟩2 and ⟨2⟩3.

**⟨1⟩2.** (2) holds.

**Proof.** At fixed $h,k$ and large $j$ take $2j$ strips, alternately the given one and its mirror. The circumference $2jk$ is even and at least four. By ⟨1⟩1 the trace is $\sum_p(d_p/\mathcal D)\operatorname{Tr}(\Theta_{p,h}\Theta_{p,h}^*)^j$, a sum of nonnegative terms. In the original reading the product of the marks at one time is a contraction. Hölder's inequality for the $h$ factors $T_{1,2jk}$ bounds the modulus by $\operatorname{Tr}T_{1,2jk}^h$. By the unmarked turn this is $\sum_p(d_p/\mathcal D)\operatorname{Tr}T_{p,h}^{2jk}\le\big(\sum_pd_p\dim K_{p,h}/\mathcal D\big)\lambda_h^{2jk}$. So each term separately has this bound. Take $2j$th roots and let $j\to\infty$. $K_{p,h}$ does not depend on $j$.

**⟨1⟩3. QED.**

**Proof.** Steps ⟨1⟩1 and ⟨1⟩2. $e^{-fkh}\lambda_h^k=e^{k\kappa_h/h}$, and the widths of the strips add up to $n$.

**Relation to PR172.** ⟨1⟩1 is [NR1 ⟨1⟩1(a), (b)](../neutral-response/proof.md#3-nr1-the-labels-and-the-pressure-of-the-modified-system) of PR172 by Claude Opus 5.6. (2) is its part (c), stated there for strips of half a block. The question about neutral coexistence and the idea to bound the turned norm of a marked strip come from the working note that became PR172. The proof here does not use PR172.

## 4. PK2. Persistence and translations on the unit cluster

**Notation.** Let $x$ be a Hermitian contraction on $k$ consecutive cells and let the ring of $n$ cells contain that support. $x_n$ is its word action on $K_{1,n}$, $U_n$ the unitary shift by one cell, and
$$
 B_n(x)=P_nx_nP_n\ \text{ on }\operatorname{ran}P_n,\qquad x_n(l)=U_n^lx_nU_n^{-l}.
$$
$U_n$ commutes with $T_{1,n}$ and $P_n$, since the shift by a cell preserves both matchings.

**Output PK2.** *Assume (L) and (Cluster). Let $n\ge4$ be even. If $k\le n/2$, then for $i=1,2$*
$$
 |\operatorname{Tr}B_{2n}(x)^i-\operatorname{Tr}B_n(x)^i|=O(e^{-cn}).
 \tag{3}
$$
*If $k\le n/8$, then uniformly in the integer $l$*
$$
 \|P_nx_n(l)P_n-B_n(x)\|=O(e^{-cn}).
 \tag{4}
$$
*Both bounds are uniform in $x$ and in $k$ in the stated ranges. (4) is an estimate on the cluster only.*

**⟨1⟩1.** (3) holds.

> **⟨2⟩1.** For $N\in\{n,2n\}$, $\operatorname{Tr}B_N(x)$ and $\operatorname{Tr}B_N(x)^2$ differ by $O(e^{-cn})$ from
> $$
>  \operatorname{Tr}\big(\widehat T_{1,N}^{\,n}x_N\big),\qquad\operatorname{Tr}\big(\widehat T_{1,N}^{\,n/2}x_N\widehat T_{1,N}^{\,n/2}x_N\big).
> $$
>
> **Proof.** The aspects $n/N$ and $n/(2N)$ lie in $[\frac14,1]$. Replace each power by $P_N$ with PK0. The errors are small in trace norm and the other factors are bounded in operator norm.
>
> **⟨2⟩2.** Each of the two traces has the same value at $N=n$ and $N=2n$ up to $O(e^{-cn})$.
>
> **Proof.** Both traces are tori of $N$ cells and height $n$ with one marked strip of $k$ cells. It carries one mark, or two marks at time distance $n/2$. In the turned reading of PK1 this strip is the same operator $\widehat\Theta_{p,n}$ for $N=n$ and $N=2n$, with norm at most $e^{\kappa_n/2}$. The rest is $\widehat{\check T}_{p,n}^{\,N-k}$ with $n/2\le N-k\le2n$. By PK0 it is $\check P_{p,n}$ up to $O(e^{-cn})$ in trace norm. So both sizes give the same number $\sum_p(d_p/\mathcal D)\operatorname{Tr}(\widehat\Theta_{p,n}\check P_{p,n})$ up to $O(e^{-cn})$. The set of labels $p$ is finite.
>
> **⟨2⟩3. QED.**
>
> **Proof.** Steps ⟨2⟩1 and ⟨2⟩2.

**⟨1⟩2.** Let $k\le n/8$. There is a number, independent of $l$, from which
$$
 c_n(l)=\operatorname{Tr}\big(B_n(x)\,U_n^lB_n(x)U_n^{-l}\big)
$$
differs by $O(e^{-cn})$ for all integers $n/3\le l\le2n/3$.

**Proof.** Insert $x_n$ and $x_n(l)$ at time distance $n/2$ on the square torus of $n$ cells and $n$ periods. By PK0 and the commutation of $U_n$ with $P_n$ its normalised trace differs from $c_n(l)$ by $O(e^{-cn})$. In the turned reading the two marked strips have fixed times and operators that do not depend on $l$. Their cyclic order is the same for all these $l$. The empty widths between them are $l-k$ and $n-l-k$, both at least $\frac n3-\frac n8$ and at most $n$. By PK0 both empty powers can be replaced by $\check P_{p,n}$. The other factors are bounded in norm by PK1. The result does not contain $l$.

**⟨1⟩3.** The conclusion of ⟨1⟩2 holds for all $0\le l<n$, with the same number.

> **⟨2⟩1.** For $n\ge n_*$ the difference of $c_n(l)$ and the number in ⟨1⟩2 is a sum of at most $b=r^2+1$ exponentials in $l$ with bases of modulus one.
>
> **Proof.** Diagonalise the restriction of $U_n$ to $\operatorname{ran}P_n$, which has dimension $r$. Each matrix entry of $B_n(x)$ contributes a coefficient times the $l$th power of a quotient of two eigenvalues. The subtracted number is one more term.
>
> **⟨2⟩2.** Let an exponential sum with $b$ such bases $\alpha_1,\dots,\alpha_b$ have modulus at most $\epsilon$ on $b$ consecutive integers. Then up to $n$ steps beyond either end of this interval its modulus is at most $b\,2^b(n+2b)^b\epsilon$.
>
> **Proof.** To go forward, translate the first integer to zero. Multiply the generating series by $\prod_{j=1}^b(1-\alpha_jz)$. The product is a polynomial in $z$ of degree at most $b-1$ with coefficients of modulus at most $2^b\epsilon$. The coefficients of the reciprocal product are bounded by those of $(1-z)^{-b}$, hence by $(n+2b)^b$ in the degrees needed. Convolution gives the bound. To go backward reverse the sequence, whose bases are the inverses. The argument allows coincident bases.
>
> **⟨2⟩3. QED.**
>
> **Proof.** For large $n$ the interval in ⟨1⟩2 contains $b$ consecutive integers, and every $0\le l<n$ is at most $n$ steps away. Apply ⟨2⟩2. The factor polynomial in $n$ is absorbed by a smaller $c$. The remaining finitely many sizes enter the constants.

**⟨1⟩4. QED.**

**Proof.** (3) is ⟨1⟩1. For (4), $P_nx_n(l)P_n=U_n^lB_n(x)U_n^{-l}$ on $\operatorname{ran}P_n$, and
$$
 \|U_n^lB_n(x)U_n^{-l}-B_n(x)\|_2^2=2\big(c_n(0)-\operatorname{Re}c_n(l)\big).
$$
Use ⟨1⟩3 and take square roots, which reduces $c$ once more. $U_n^n=1$ on the unit puncture, so all integers $l$ are covered.

**Use of the rate.** An exponential rate is used at two places only, to absorb the polynomial factor in ⟨1⟩3 and to sum over doublings in PK3 ⟨1⟩2. No separation of the momenta inside the cluster is used.

## 5. PK3. A fixed local field that separates two states

**The half-ring form.** For even $n\ge4$ identify $K_{1,n}=L^2(\mathfrak A_n,\operatorname{tr})$ with $\mathfrak A_n=\operatorname{End}(Y^{n/2})$ by the fold of PR159.4 ⟨1⟩1 ⟨2⟩1–3. A word $x\in\mathfrak A_n$ on one half acts by left multiplication. By A1 (T), for Hermitian $x$ its mirror $x^\vee$ on the other half acts by right multiplication by $x$. In PR159.4 the half that acts by left multiplication is the second half of the word. Below, *left* refers to the multiplication.

$T_{1,n}$ is positive and self-adjoint on this space. It is also a completely positive map of $\mathfrak A_n$. The open halves act by congruence, and each of the two cut gates by a sandwich of $S(F)=F\ge0$ tensored with the variable. No invertibility of $F$ is used. Positive definiteness enters PR159.4 only in a later substep. Put $\tau_n=(T_{1,n}/\lambda_n)^n$. It is completely positive and commutes with the adjoint, and $0\le\tau_n\le1$ on $L^2(\mathfrak A_n)$.

**Output PK3.** *Assume (L) and (Cluster). There are $m\in8\mathbb N$, a positive contraction $a\in\operatorname{End}(Y^{m/2})$ with $a^\vee=a$, and $\sigma>0$ as follows. At every sufficiently large $n=2^jm$ there are unit vectors $\xi_n^+,\xi_n^-\in\operatorname{ran}P_n$ with*
$$
 \langle\xi_n^+,a_n(l)\xi_n^+\rangle-\langle\xi_n^-,a_n(l)\xi_n^-\rangle\ge\sigma
 \qquad(0\le l<n).
 \tag{5}
$$
*One can take $\sigma=1/(2\sqrt{8r})$. The block $m$ and the word $a$ are fixed before $n$ grows. They depend on the face, and $m$ is not computed.*

(5) holds at every position. The two expectations themselves depend on the position only by $O(e^{-cn})$, by (4), and this is known on $\operatorname{ran}P_n$ only.

**⟨1⟩1.** At every large $m\in8\mathbb N$ there is a projection $x\in\mathfrak A_m$ with
$$
 \operatorname{Tr}B_m(x)^2-\tfrac1r\big(\operatorname{Tr}B_m(x)\big)^2\ge\tfrac14 .
 \tag{6}
$$

> **⟨2⟩1.** There is a Hermitian $Z\in\operatorname{ran}P_m$ with $\|Z\|_2=1$ and $\|Z_+\|_2^2=\|Z_-\|_2^2=\frac12$, where $Z_\pm$ are the positive and negative parts in $\mathfrak A_m$ and $\|X\|_2^2=\operatorname{tr}(X^*X)$.
>
> **Proof.** $T_{1,m}$ commutes with the adjoint. So the Hermitian elements of $\operatorname{ran}P_m$ form a real space of dimension $r\ge2$, whose unit sphere is connected. The continuous odd function $Z\mapsto\|Z_+\|_2^2-\|Z_-\|_2^2$ has a zero there.
>
> **⟨2⟩2.** The positive unit vectors $Z'_\pm=\sqrt2\,Z_\pm$ are within $O(e^{-cm})$ of their projections by $P_m$.
>
> **Proof.** (Cluster) gives $\langle Z,\tau_mZ\rangle\ge1-O(e^{-cm})$. The cross term $\langle Z_+,\tau_mZ_-\rangle$ is nonnegative, since $\tau_m$ preserves the cone. So $\langle Z_+,\tau_mZ_+\rangle+\langle Z_-,\tau_mZ_-\rangle$ is at least as large. Each of these two terms is at most $\frac12$, so each $\langle Z'_\pm,\tau_mZ'_\pm\rangle\ge1-O(e^{-cm})$. On the range of $1-P_m$ one has $\tau_m\le\frac12$. Hence $\|(1-P_m)Z'_\pm\|_2^2=O(e^{-cm})$. Take square roots.
>
> **⟨2⟩3.** Let $x\in\mathfrak A_m$ be the support projection of $Z_+$, acting on the left half. The largest and smallest eigenvalues of $B_m(x)$ differ by at least $1-O(e^{-cm})$.
>
> **Proof.** Its expectations in $Z'_+$ and $Z'_-$ are one and zero. Project both vectors by $P_m$ and normalise. By ⟨2⟩2 this changes the expectations by $O(e^{-cm})$.
>
> **⟨2⟩4. QED.**
>
> **Proof.** The left side of (6) is the sum of the squared deviations of the $r$ eigenvalues of $B_m(x)$ from their mean. It is at least half the square of the difference in ⟨2⟩3. This is (6) for large $m$.

**⟨1⟩2.** One can fix $m$ and $x$ such that the left side of (6), formed with $B_n(x)$ in place of $B_m(x)$, is at least $\frac18$ for all $n=2^jm$, $j\ge0$.

**Proof.** The width of $x$ is $m/2\le n/2$. By (3) the two traces change by at most $Ce^{-cn}$ from $n$ to $2n$, with $C,c$ independent of the contraction and of $m$. As $0\le B_n(x)\le1$ on an $r$-dimensional space, $\frac1r(\operatorname{Tr}B)^2$ changes by at most twice the change of $\operatorname{Tr}B$. The sum of these errors over $n=2^jm$, $j\ge0$, tends to zero as $m\to\infty$. Choose $m\ge n_*$ large enough and then take its $x$ from ⟨1⟩1, once and for all.

**⟨1⟩3.** Let $\Psi\in\operatorname{ran}P_n$ be a unit vector and $H=(\Psi\Psi^*)^{1/2}\in\mathfrak A_n$. Then $H$ is a positive unit vector within $O(e^{-cn})$ of $\operatorname{ran}P_n$, and $\langle H,yH\rangle=\langle\Psi,y\Psi\rangle$ for every word $y$ on the left half.

> **⟨2⟩1.** With $J=(\Psi^*\Psi)^{1/2}$,
> $$
> \langle H,\tau_nH\rangle+\langle J,\tau_nJ\rangle\ge2\operatorname{Re}\langle\Psi,\tau_n\Psi\rangle .
> $$
>
> **Proof.** By the polar decomposition the matrix with diagonal $H,J$ and off-diagonal entries $\Psi,\Psi^*$ is positive in $M_2(\mathfrak A_n)$. So is the matrix with $-\Psi,-\Psi^*$. Apply $\tau_n$ to every entry of the first, using complete positivity. Pair the result with the second by the matrix trace and $\operatorname{tr}$. The value is nonnegative and is the difference of the two sides.
>
> **⟨2⟩2.** $H$ is a unit vector within $O(e^{-cn})$ of $\operatorname{ran}P_n$.
>
> **Proof.** $\|H\|_2=\|J\|_2=1$. The right side of ⟨2⟩1 is $2-O(e^{-cn})$ and each term on the left is at most one. So $\langle H,\tau_nH\rangle\ge1-O(e^{-cn})$, and the estimate of ⟨1⟩1 ⟨2⟩2 applies.
>
> **⟨2⟩3. QED.**
>
> **Proof.** $H\ge0$ by definition. By cyclicity $\operatorname{tr}(\Psi^*y\Psi)=\operatorname{tr}(HyH)$. With ⟨2⟩2 this is the claim. It is not claimed that $H$ is close to $\Psi$.

**⟨1⟩4. QED.**

> **⟨2⟩1.** Let $n=2^jm\ge4m$, and put $x$ of ⟨1⟩2 on an arc in the left half. There are unit vectors $\xi_n^\pm\in\operatorname{ran}P_n$ for which the difference of the expectations is at least $1/\sqrt{8r}-O(e^{-cn})$, both for $x$ there and for its mirror $x^\vee$ in the other half.
>
> **Proof.** The sum of the squared deviations is at most $r$ times the squared spread. So by ⟨1⟩2 the largest and smallest eigenvalues of $B_n(x)$ differ by at least $1/\sqrt{8r}$. Take unit eigenvectors in $\operatorname{ran}P_n$ and replace them by the positive vectors $H_\pm$ of ⟨1⟩3, with the same expectations of $x$. In $H_\pm$ the mirror has exactly the same expectation as $x$, since $\operatorname{tr}(HHx)=\operatorname{tr}(HxH)$. Project to $\operatorname{ran}P_n$ and normalise, with exponentially small errors.
>
> **⟨2⟩2.** (5) holds for $a=\frac12(x+x^\vee)$ on the same $m/2$ cells and $\sigma=1/(2\sqrt{8r})$.
>
> **Proof.** The mirror is a translate of the word $x^\vee$. The width $m/2$ is at most $n/8$. So by (4) the expectations of $x$ and of $x^\vee$ in $\xi_n^\pm$ depend on the position only by $O(e^{-cn})$. By ⟨2⟩1 the difference for $a_n(l)$ is at least $1/\sqrt{8r}-O(e^{-cn})$ for every $l$. This is at least $\sigma$ for large $n$.
>
> **⟨2⟩3.** $0\le a\le1$ and $a^\vee=a$.
>
> **Proof.** The transpose preserves adjoints, positivity and the norm, so $0\le a\le1$. With the symmetric cup $x^{\vee\vee}=x$, so $a^\vee=a$.
>
> **⟨2⟩4. QED.**
>
> **Proof.** Steps ⟨2⟩2 and ⟨2⟩3, with $m$ and $x$ fixed in ⟨1⟩2 before $n$.

## 6. PK4. The kink at zero field

**Setting.** Let $m\in8\mathbb N$ and let $a\in\operatorname{End}(Y^{m/2})$ be a positive contraction with $a^\vee=a$. Write $n=Nm$ with $N\ge4$ even. In each consecutive block of $m$ cells place $a$ on the central $m/2$ cells, with $m/4$ free cells on both sides. $\mathsf a_N$ is the sum of the $N$ word actions, which commute since their arcs are disjoint. For $t\in\mathbb R$ put $E_N(t)=e^{t\mathsf a_N}$ and
$$
 \Phi_N(t)=\frac1N\log\big\|T_{1,n}^{m/2}E_N(t)T_{1,n}^{m/2}\big\|,\qquad
 \Phi(t)=\lim_{N\to\infty,\ N\text{ even}}\Phi_N(t).
$$
The field acts once in every block of $m$ cells and $m$ periods. $\Phi$ is a pressure **per block**, in the unit puncture.

**Output PK4.** *(i) Assume (L) only. For every such $m$ and $a$ the limit exists for every real $t$ and is finite. It is convex with slopes in $[0,1]$, and $\Phi(0)=fm^2$.*

*(ii) Assume (L) and (Cluster), and let $m,a,\sigma$ be those of PK3. Then*
$$
 \Phi(0)=fm^2,\qquad\Phi'(0+)-\Phi'(0-)\ge\sigma>0 .
 \tag{7}
$$

**Order of the limits.** The face is given first. Then $m$ and $a$ are chosen. Then $N\to\infty$ through even values at fixed $t$. Only then $t\to0+$ or $t\to0-$. Nothing is claimed for odd $N$ or for $t$ that depends on $N$.

**⟨1⟩1.** (i) holds.

> **⟨2⟩1.** For every positive integer $M$ and $h=Mm$ the trace $Z_t(N,M)=\operatorname{Tr}\big(T_{1,Nm}^{m/2}E_N(t)T_{1,Nm}^{m/2}\big)^M$ satisfies
> $$
>  \mathcal DZ_t(N+N',M)\le\big(\mathcal DZ_t(N,M)\big)\big(\mathcal DZ_t(N',M)\big)\qquad(N,N'\ge4\text{ even}).
> $$
>
> **Proof.** Cut into the $N$ equal blocks. By PK1, $\mathcal DZ_t(N,M)=\sum_pd_p\operatorname{Tr}\Theta_{p,h}^N$ for the strip of one block with $M$ marks $e^{ta}$. If $t>0$ these are contractions after division by a scalar, which is restored on both sides. The strip is its own mirror, since the mark is centred and $(e^{ta})^\vee=e^{ta}$. So $\Theta_{p,h}$ is Hermitian. For even $N$ the sum is $\sum_iw_i\lvert\theta_i\rvert^N$ over all eigenvalues with weights $w_i\ge1$. The sum at $N+N'$ is at most the product of those at $N$ and $N'$. Keep the diagonal terms of the product.
>
> **⟨2⟩2.** $N\Phi_N(t)$ is subadditive on even $N\ge4$.
>
> **Proof.** $E_N(t)$ is positive definite and $T_{1,Nm}\ne0$, so the operator whose powers define $Z_t$ is positive and nonzero. Take logarithms in ⟨2⟩1, divide by $M$ and let $M\to\infty$ at fixed $N,N'$. Each term tends to the logarithm of a norm.
>
> **⟨2⟩3.** The limit $\Phi(t)$ exists and is finite for every real $t$, and $\Phi(0)=fm^2$.
>
> **Proof.** $\Phi_N(0)=m\Lambda_{Nm}/N\to fm^2$. The bounds $e^{N\min(0,t)}\le E_N(t)\le e^{N\max(0,t)}$ bound $\Phi_N(t)-\Phi_N(0)$ by $\min(0,t)$ and $\max(0,t)$. For fixed even $L\ge4$ write every large even $N$ as $kL+j$ with $4\le j<L+4$ even. Subadditivity gives $\limsup_N\Phi_N(t)\le\Phi_L(t)$, so the limit exists.
>
> **⟨2⟩4.** $\Phi$ is convex with slopes in $[0,1]$.
>
> **Proof.** For a vector with nonzero image under $T_{1,n}^{m/2}$ the logarithm of its Rayleigh quotient divided by $N$ is, up to a constant, $\frac1N$ times the logarithm of a positive sum of exponentials $e^{ts}$ with $0\le s\le N$. It is convex in $t$ with slopes in $[0,1]$. Both properties pass to the supremum over these vectors, which is $\Phi_N$, and to the limit.
>
> **⟨2⟩5. QED.**
>
> **Proof.** Steps ⟨2⟩3 and ⟨2⟩4.

*From here on (Cluster) is assumed, and $m,a,\sigma$ are those of PK3.*

**⟨1⟩2.** Let $N=2^j$ with $j$ sufficiently large, $n=Nm$ and $\bar a_N^\pm=N^{-1}\langle\xi_n^\pm,\mathsf a_N\xi_n^\pm\rangle$. Then $\bar a_N^+-\bar a_N^-\ge\sigma$, and for either sign and every real $t$
$$
 \Phi_N(t)\ge\frac{m\Lambda_{Nm}}N+t\,\bar a_N^\pm-O(e^{-cNm}).
 \tag{8}
$$

**Proof.** The first claim is (5) at the $N$ block positions. For the second let $\xi=\xi_n^\pm$ and use the trial vector $T_{1,n}^{-m/2}\xi$, where the inverse is taken on $\operatorname{ran}P_n$ only. By (Cluster) its squared norm is at most $\lambda_n^{-m}\exp(mC_0e^{-c_0n}/n)$. The numerator of the Rayleigh quotient is $\langle\xi,E_N(t)\xi\rangle\ge\exp\big(t\langle\xi,\mathsf a_N\xi\rangle\big)$, by Jensen's inequality for the spectral measure of $\mathsf a_N$ in $\xi$. Take logarithms and divide by $N$. $T_{1,n}$ need not be invertible off the cluster, and no factorisation of expectations of the $N$ marks is used.

**⟨1⟩3.** (ii) holds.

**Proof.** Pass to a subsequence of $N=2^j$ along which $\bar a_N^+$ and $\bar a_N^-$ converge to $\bar a^\pm\in[0,1]$. Then $\bar a^+-\bar a^-\ge\sigma$. By (i) the limit along the subsequence is $\Phi$, and (8) gives $\Phi(t)\ge\Phi(0)+t\,\bar a^\pm$ for every $t$. So both numbers are subgradients of the convex function $\Phi$ at zero. Hence $\Phi'(0+)\ge\bar a^+$ and $\Phi'(0-)\le\bar a^-$.

**⟨1⟩4. QED.**

**Proof.** Steps ⟨1⟩1 and ⟨1⟩3.

**Normalisation.** The jump is at least $\sigma$ per block, hence $\sigma/m^2$ per original cell and period. Replacing $F$ by $cF$ with $c>0$ adds $2m^2\log c$ to $\Phi$ and does not change the jump.

## 7. Lemma R1. The diamond for a strand without unit and a face with a kernel

*By the referee of the original text, Claude Opus 5.6. PR125 S4 is stated for a generating site that contains the unit and for a positive definite face. PK5 uses it for the strand $u$ and for $F\ge0$. This lemma supplies the step.*

**Inputs.** $u=\bar u$ with symmetric standard cup $R$. $u$ need not contain the unit or generate. $F\in\operatorname{End}(uu)$, $F\ge0$, $S(F)=F$. $q\ge2$ is even and $X=u^q$. $D=L_{q-1}^{1/2}L_{q-2}\cdots L_0$ is the lower half-diamond [PR125 (8)](../rg/spatial.md#4-the-square-recursion-and-its-actual-cylinder) on $XX$, where $L_k$ is the product of $F$ on the bonds with left endpoints $q-k,q-k+2,\dots,q+k$. $D_A,D_B$ are the products of $D$ on the two matchings of the $2N$ letters $X$ of a ring of $2Nq$ strands, $N\ge4$ even. $T$ is the transfer of $F$ on that ring.

**Output R1.** *(a) $S_X(D^*D)=D^*D$. (b) $D_BD_A^*=T^{q/2}$ in every puncture. (c) $D^\vee=D^*$.*

**⟨1⟩1.** (a) and (b) hold if $F>0$.

**Proof.** PR125 S4 ⟨1⟩1–3 uses the site only through its symmetric cup, the zigzags, nested cups, A24.1, the disk equality of A52 §1 step 1, and A1 items 1–3. These are stated for arbitrary objects. The unit summand and generation enter PR125 §§1–3 through ranks and gains, and no step of S4 ⟨1⟩1–3 cites them.

**⟨1⟩2.** (a) and (b) hold if $F\ge0$.

**Proof.** Put $F_\epsilon=F+\epsilon(1+RR^*)$, $\epsilon>0$. Then $F_\epsilon>0$, and $S(F_\epsilon)=F_\epsilon$ by A24.1. The square root is norm continuous on positive elements of a finite-dimensional algebra. Both sides of (a) and (b) are finite products of gates and square roots of gates. Let $\epsilon\downarrow0$ in ⟨1⟩1.

**⟨1⟩3.** (c) holds.

**Proof.** $F^\vee=S^2(F)=F$ by PR20 §1 step 4. The transpose is a star-preserving anti-automorphism, so $(F^{1/2})^\vee=F^{1/2}$. It maps the bond with left endpoint $j$ to that with left endpoint $2q-j$. The set $\{q-k,q-k+2,\dots,q+k\}$ is invariant. Hence $L_k^\vee=L_k$ and $(L_{q-1}^{1/2})^\vee=L_{q-1}^{1/2}$. Reversing the order gives $D^\vee=L_0\cdots L_{q-2}L_{q-1}^{1/2}=D^*$.

**⟨1⟩4. QED.**

**Proof.** Steps ⟨1⟩2 and ⟨1⟩3.

## 8. PK5. Local realisation and positivity

**Setting.** Keep the setting of PK4 with a positive contraction $a=a^\vee$ on the central $m/2$ cells. Put $X=u^m$, so a block is $XX$. $D$ is the half-diamond of Lemma R1 for $q=m$. $a_{\rm mid}\in\operatorname{End}(XX)$ is $a$ padded with the two identity margins of the block. Put
$$
 F_{\rm in}(t)=D^*e^{ta_{\rm mid}}D,\qquad F_{\rm out}=D^*D .
$$
Take $F_{\rm in}(t)$ on the pairs $XX$ inside the blocks and $F_{\rm out}$ on the pairs $XX$ across the block boundaries.

**Output PK5.** *Assume (L) only.*

- *Both faces are positive for every real $t$. The positive sandwich of their two layers on the unit space of $2N$ letters $X$ has the same nonzero spectrum as $T_{1,n}^{m/2}E_N(t)T_{1,n}^{m/2}$. So the logarithm of its largest eigenvalue, divided by $N$, is $\Phi_N(t)$.*
- *$S_X(F_{\rm out})=F_{\rm out}\ge0$, and $S_X(F_{\rm in}(t))$ is Hermitian for every real $t$.*
- *If $F>0$, then both faces and both turns are positive definite for all $t$ in some open interval that contains zero.*

***The pair is staggered.** At $t=0$ both faces are $D^*D$, one face equal to its own turn. It is not claimed that $S_X(F_{\rm in}(t))=F_{\rm in}(t)$ for $t\ne0$. For the field of PK4(ii) the two faces differ at every $t\ne0$, by [Lemma R2](#9-lemmas-r2-and-s1). No exact turn as in PR151 data (F) is established at $t\ne0$, so PR151, PR156, PR162 and PR173 cannot be quoted there.*

**⟨1⟩1.** The sandwich has the claimed nonzero spectrum.

**Proof.** Let $D_A,D_B$ be the products of $D$ on the pairs inside and across the blocks. By Lemma R1(b) $D_BD_A^*=T_{1,n}^{m/2}$ on the unit space, with all seam recuts, since $m$ is even. The two layers are $D_A^*E_N(t)D_A$ and $D_B^*D_B$. The marks act at the flat centre of the $A$ diamonds, which lies between two half-layers $A^{1/2}$ of the fine lattice. By cyclicity of the traces of all positive integer powers, the sandwich has the nonzero spectrum of $D_BD_A^*E_N(t)D_AD_B^*=T_{1,n}^{m/2}E_N(t)T_{1,n}^{m/2}$.

**⟨1⟩2.** The statements on the turns hold.

**Proof.** $S_X(F_{\rm out})=F_{\rm out}$ is Lemma R1(a). $a_{\rm mid}$ is centred in the block and $a^\vee=a$, so $(e^{ta_{\rm mid}})^\vee=e^{ta_{\rm mid}}$. With Lemma R1(c), $F_{\rm in}(t)^\vee=D^\vee e^{ta_{\rm mid}}(D^*)^\vee=F_{\rm in}(t)$. $F_{\rm in}(t)$ is Hermitian, so $S_X(F_{\rm in}(t))^*=S_X^{-1}(F_{\rm in}(t))=S_X(F_{\rm in}(t))$ by PR20 §1 step 4.

**⟨1⟩3.** The statements on positivity hold.

**Proof.** Both faces are positive by their formulas. Let $F>0$. Then $D$ is invertible, so both faces are positive definite for every $t$. At $t=0$ both turns equal $D^*D>0$. $m$ is fixed, so by continuity $S_X(F_{\rm in}(t))$ stays positive definite near zero. The interval depends on $m$ and the face, and no lower bound for its length is given.

**⟨1⟩4. QED.**

**Proof.** Steps ⟨1⟩1, ⟨1⟩2 and ⟨1⟩3.

## 9. Lemmas R2 and S1

*Both by the referee of the original text, Claude Opus 5.6.*

### Lemma R2. The pair is staggered at every nonzero field

**Inputs.** (L) and (Cluster), $m$ and $a$ from PK3, (7), PK5 and Lemma R1.

**Output R2.** *$F_{\rm in}(t)\ne F_{\rm out}$ for every real $t\ne0$.*

This uses (7) and is not claimed for an arbitrary positive contraction $a$.

**⟨1⟩1.** $G=D^*a_{\rm mid}D\ne0$.

**Proof.** Suppose $G=0$. Then $a_{\rm mid}^{1/2}D=0$, so $e^{ta_{\rm mid}}D=D$ for all $t$. The products over the blocks give $E_N(t)D_A=D_A$. By PK5 ⟨1⟩1 $\Phi_N(t)=\Phi_N(0)$ for all $N$ and $t$, against (7).

**⟨1⟩2.** For $t\ne0$ there are $c_t>0$ and a sign $\varsigma$ with $\varsigma(e^{ts}-1)\ge c_ts$ for $0\le s\le1$.

**Proof.** For $t>0$ take $\varsigma=1$, $c_t=t$. For $t<0$ take $\varsigma=-1$, $c_t=1-e^t$, and use that $1-e^{ts}$ is concave in $s$ and vanishes at $s=0$.

**⟨1⟩3. QED.**

**Proof.** Since $0\le a_{\rm mid}\le1$, ⟨1⟩2 gives $\varsigma(F_{\rm in}(t)-F_{\rm out})\ge c_tG$. The right side is positive and nonzero by ⟨1⟩1.

### Lemma S1. The top of the marked transfer lies in the unit puncture

**Inputs.** (L), PK1, and the setting of PK4 for any positive contraction $a=a^\vee$. $N\ge4$ is even, $n=Nm$, $t$ is real, and $V_p=T_{p,n}^{m/2}E_N(t)T_{p,n}^{m/2}$ with the word action of $E_N(t)$ in the puncture $p$. From PR10 §1, $\lvert(C^{-1})_{pq}\rvert\le d_pd_q/\mathcal D$ and $(C^{-1})_{1q}=d_q/\mathcal D$.

**Output S1.** *$\|V_p\|\le\|V_1\|$ for every simple $p$. So $\Phi$ is also the pressure per block of all punctures together, along even $N$.*

**⟨1⟩1.** For every $M\ge1$ and $h=Mm$, $\operatorname{Tr}V_p^M=\sum_q(C^{-1})_{pq}\operatorname{Tr}\Theta_{q,h}^N$ with the strip of one block.

**Proof.** The turned reading of the diagram is the product of $N$ equal marked strips of PK1 ⟨1⟩1. Apply the inverse of A52.1 (1).

**⟨1⟩2.** $\operatorname{Tr}V_p^M\le d_p\operatorname{Tr}V_1^M$.

**Proof.** $\Theta_{q,h}$ is Hermitian by PK4 ⟨1⟩1 ⟨2⟩1 and $N$ is even, so $\operatorname{Tr}\Theta_{q,h}^N\ge0$. Insert the bounds on $C^{-1}$ in ⟨1⟩1.

**⟨1⟩3. QED.**

**Proof.** $V_p\ge0$. Take $M$th roots in ⟨1⟩2 and let $M\to\infty$. An empty puncture has norm zero.

## 10. Limits of the result

- **One supplied family.** The block, the mark and all constants belong to one face. The block may be arbitrarily large across different faces. It is not computed, because $n_*$ and the rates in FR4 are not. No common block, jump per area or interval of $t$ over a compact family is given.
- **No direction inside the cone.** The derivative is not taken along single faces with $S(F)=F$. Averaging the field with its quarter turn need not keep the difference of the two slopes. **Open:** whether a variation inside the cone exists if the turn does not exchange the limiting vacua.
- **A kernel.** With the field, one block has a Hermitian turned operator, so an even number of blocks has a positive one. For semidefinite $F$ it is not asserted that each turned face is positive.
- **What is needed.** The kink uses (Cluster) with $r\ge2$. A second level that is close at one size only gives no such conclusion here. For that situation see [PR172 NR2](../neutral-response/proof.md#4-nr2-the-slope-of-the-pressure).
- **Two slopes.** Two subgradients are produced, and no decomposition into $r$ phases. A kink is not shown to imply coexistence. Nothing is said on heat, $\kappa_n$ or the number of vacua at $t\ne0$.
- **No selection.** The rule is supplied and flows to a constant record. No statement is made on a non-summable rule, on charged vacua over a simple unit ground, on a marked return, on the existence of a rule that passes the joint test, or on PR0.
