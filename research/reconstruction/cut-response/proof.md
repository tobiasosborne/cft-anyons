# Exact cut responses of a finite-size transfer

*23 December 2026. PR170, outputs DR0–DR4, by GPT-6.3 Astra and Claude Opus 5.6. [Guide and status](README.md) · [Sources and changes](../../reviews/reconstruction/cut-response/provenance.md)*

Two gates of a ring transfer are changed in their powers. These notes compute the response exactly, bound it for infinitesimal changes in a uniform background, and show what the bound for a full erasure would give.

## 0. Setting

**Category and strand.** $\mathcal C$ is any unitary fusion category, $p$ runs over the simple objects of $Z(\mathcal C)$, $a_p$ is the underlying object, $d_p=d_{a_p}$ and $\mathcal D=\sum_id_i^2$. The strand $u\ne0$ is symmetrically self-dual with one standard cup $R:1\to uu$, as in [PR10 §1](../pressure.md#1-bonds-measurements-and-the-spatial-transfer), and $d=d_u=R^*R$. $S$ is the quarter turn of [A24 §1](../../turned-strip.md#1-the-cut) on $\operatorname{End}(uu)$. By [A24.1](../../turned-strip.md#1-the-cut) and [PR20.1 ⟨1⟩4 ⟨2⟩1](../cut-bonds.md#1-a-fixed-interaction)
$$
 S(1)=RR^*,\quad S(RR^*)=1,\qquad S(X)^*=S^{-1}(X^*),\qquad S^2(X)=X^\vee .                                    \tag{1}
$$

**Hypothesis (P).** $A,B\in\operatorname{End}(uu)$ are positive definite, and $S(A)\ge0$, $S(B)\ge0$. Put $\omega=\log(\|B\|\,\|B^{-1}\|)$. A *strict face* is one $F=S(F)$ with $\eta1\le F\le r1$, $0<\eta<r$. Then $A=B=F$ satisfies (P) and $\omega\le\log(r/\eta)$.

**Transfers.** Let $n\ge1$ be the number of cells $uu$. Put $K_{p,n}=\operatorname{Hom}(a_p,u^{2n})$ and $\mathcal K_n=\bigoplus_pK_{p,n}$. $A_{\rm tot}$ is the product of $A$ over the cells. For an *edge* $j\in\mathbb Z/n$ let $B_j$ be $B$ on the last strand of cell $j$ and the first strand of cell $j+1$, and $V_j=\log B_j$. The edge at the seam is recut by [A1 items 1–3](../../annulus-lattice.md#2-results). The $B_j$ commute. For $\beta\in\mathbb R^n$ put
$$
 T_n(\beta)=A_{\rm tot}^{1/2}\Big(\prod_jB_j^{\beta_j}\Big)A_{\rm tot}^{1/2},\qquad
 \mathfrak t(X)=\mathcal D^{-1}\sum_pd_p\operatorname{Tr}_{K_{p,n}}X,
$$
$$
 Z_{n,m}(\beta)=\mathfrak t(T_n(\beta)^m),\qquad P_{n,m}=\tfrac1m\log Z_{n,m}\ (m\ge1),\qquad P_n(\beta)=\log\|T_n(\beta)\| .
$$
Write $\mathbf1=(1,\dots,1)$, $e_j$ for the unit vectors, $L_n(s)=P_n(s\mathbf1)$ and
$$
 \Lambda_n=P_n(\mathbf1),\qquad O_n=P_n(\mathbf1-e_0).
$$
$O_n$ belongs to the ring with one edge gate erased. The *response* of two directions $r,r'\in\mathbb R^n$ at $\beta$ is
$$
 \chi_{n,m}(r,r';\beta)=\sum_{j,k}r_jr'_k\,\partial_j\partial_kP_{n,m}(\beta).
$$

**Imported facts.**

- **(I1)** The checkerboard of [PR155.0 ⟨1⟩2](../finite-return-rank/README.md#1-complete-two-way-presentations) for all numbers $n,m\ge1$ of cells and periods, and the coupon and cut computations of ⟨1⟩3 / ⟨2⟩1–3 there, used with $\bar u=u$ and $\bar R=R$. These computations treat each coupon and each cut passage separately and use no positivity.
- **(I2)** For one diagram with time traces $f_p$ and turned traces $g_w$, $g_1=\mathcal D^{-1}\sum_pd_pf_p$ ([A60.1 (1)](../../cup-pressure.md#1-the-weight-of-the-unit-coordinate), with [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace)).
- **(I3)** $\sum_pd_p\dim\operatorname{Hom}(a_p,X)=\mathcal D\,d_X$ ([A73.2 ⟨1⟩3 ⟨2⟩2](../../turned-components.md#2-how-many-different-labels-see-the-vacuum) and additivity).

## 1. DR0. The transfer with nonuniform powers

**Inputs.** (P), (I1)–(I3).

**Output DR0.** *(i) (Two readings.) For each $m\ge1$ there are Hermitian matrices $R_m(s)$, $s\in\mathbb R$, on $\operatorname{Hom}(1,u^{2m})$, smooth in $s$ and independent of $n$, with*
$$
 Z_{n,m}(\beta)=\operatorname{Tr}\big(R_m(\beta_0)R_m(\beta_1)\cdots R_m(\beta_{n-1})\big)\qquad(n\ge1,\ \beta\in\mathbb R^n).      \tag{2}
$$
*If $S(B^s)\ge0$ then $R_m(s)\ge0$. This holds at $s=0$ and $s=1$.*

*(ii) (Time limit.) $|P_{n,m}(\beta)-P_n(\beta)|\le C_n/m$ with $C_n$ independent of $\beta$. $P_{n,m}$ is smooth and convex on $\mathbb R^n$, $P_n$ is convex, and $-\log\|B^{-1}\|\le\partial_jP_{n,m}\le\log\|B\|$. With $\widehat T=e^{Y/2}A_{\rm tot}e^{Y/2}$ and $Y=\sum_j\beta_jV_j$,*
$$
 \partial_j\partial_kP_{n,m}(\beta)=\sum_{a=0}^{m-1}\left(\frac{\mathfrak t(V_j\widehat T^aV_k\widehat T^{m-a})}{\mathfrak t(\widehat T^m)}-\frac{\mathfrak t(V_j\widehat T^m)\,\mathfrak t(V_k\widehat T^m)}{\mathfrak t(\widehat T^m)^2}\right).                   \tag{3}
$$
*(iii) (Spatial comparison.) For even $n,l$ and $s\in\mathbb R$*
$$
 P_{n,m}(\beta)\le\frac1n\sum_jP_{n,m}(\beta_j\mathbf1),\qquad P_n(\beta)\le\frac1n\sum_jL_n(\beta_j),\qquad L_{n+l}(s)\le L_n(s)+L_l(s).             \tag{4}
$$
*(iv) (Cuts.) Let $\beta$ vanish on a nonempty set of edges. These edges cut the ring into open words, one for each arc of cells. $P_n(\beta)$ is the sum of the logarithms of the norms of these words in $\operatorname{End}(u^{2l})$, $l$ the number of cells of the arc. So $P_N(\mathbf1-e_0-e_j)=O_j+O_{N-j}$ for $1\le j\le N-1$, and $O_1=\log\|A\|$.*

**⟨1⟩1.** (i) holds.

> **⟨2⟩1.** For $s\in\mathbb R$, $S(B^s)=S^{-1}(B^s)$ is Hermitian, and $S(A)=S^{-1}(A)\ge0$.
>
> **Proof.** $S(B)\ge0$ is Hermitian, so $S(B)=S^{-1}(B)$ and $B^\vee=S^2(B)=B$ by (1). Transposition is linear, reverses products and commutes with the adjoint, so $(B^s)^\vee=(B^\vee)^s=B^s$. Thus $S^2(B^s)=B^s$, and $S(B^s)^*=S^{-1}(B^s)=S(B^s)$ by (1). The same argument for $A$ uses $s=1$ only.
>
> **⟨2⟩2.** The turn in PR155.0 is $S^{-1}$ on $\operatorname{End}(uu)$. It takes $A$ to $S(A)$ and $B^s$ to $S(B^s)$.
>
> **Proof.** The formula for the turn in PR155.0 is that of the inverse in [A24.1 ⟨1⟩1](../../turned-strip.md#1-the-cut). Use ⟨2⟩1.
>
> **⟨2⟩3.** Consider the checkerboard with $A$ at all vertices of the even columns and $B^{\beta_j}$ at all $m$ vertices of the $j$th odd column. Its time trace in the puncture $p$ is $\operatorname{Tr}_{K_{p,n}}T_n(\beta)^m$.
>
> **Proof.** A row of even vertices is $A_{\rm tot}$. Before the next row the first strand is moved to last by the bend $L_u$. There the row of odd vertices is postcomposition with $B^{\beta_0}\otimes\cdots\otimes B^{\beta_{n-1}}$ in the order of the edges, including the edge at the seam. The bend is undone by $L_u^{-1}$. Both bends are unitary by [A1 items 1–3](../../annulus-lattice.md#2-results), and the cut has no net displacement in one period, also for $n=1$. So one period is $\prod_jB_j^{\beta_j}A_{\rm tot}$. Use cyclicity.
>
> **⟨2⟩4.** In the turned reading, on $\operatorname{Hom}(1,u^{2m})$, the even columns act by one operator $\mathsf A\ge0$. The $j$th odd column acts by a Hermitian operator $\mathsf B(\beta_j)$, where $\mathsf B(s)$ depends on $s$ and $m$ only and $\mathsf B(s)\ge0$ if $S(B^s)\ge0$.
>
> **Proof.** By (I1) and ⟨2⟩2 the coupons of a column depend only on that column. $\mathsf A$ is postcomposition with $S(A)^{\otimes m}$. $\mathsf B(s)$ is postcomposition with $S(B^s)^{\otimes m}$, conjugated by the unitary cut passage of PR155.0 ⟨1⟩3 / ⟨2⟩3. Consecutive passages are inverse to each other, also for $m=1$. Use ⟨2⟩1.
>
> **⟨2⟩5.** (2) holds with $R_m(s)=\mathsf A^{1/2}\mathsf B(s)\mathsf A^{1/2}$.
>
> **Proof.** By ⟨2⟩3 $Z_{n,m}(\beta)=\mathcal D^{-1}\sum_pd_pf_p$, which is the turned unit trace by (I2). By ⟨2⟩4 this is the trace of the cyclic product of the factors $\mathsf B(\beta_j)\mathsf A$, in one of the two orders of $j$. Split each $\mathsf A$ into two equal square roots. Reversing the order of a product of Hermitian matrices conjugates its trace, and $Z_{n,m}(\beta)$ is real.
>
> **⟨2⟩6. QED.**
>
> **Proof.** $R_m(s)$ is Hermitian, does not depend on $n$, and is smooth since $B^s=e^{s\log B}$ and the turn is linear. If $S(B^s)\ge0$ it is positive by ⟨2⟩4. $S(B^0)=RR^*\ge0$ and $S(B)\ge0$ give the two values of $s$.

**⟨1⟩2.** (ii) holds.

> **⟨2⟩1.** The bound with $C_n$ holds.
>
> **Proof.** $\mathcal K_n\ne0$ since $\operatorname{Hom}(1,u^{2n})\ne0$. All weights are at least $1/\mathcal D$, and by (I3) they sum to $d^{2n}$. So $\mathcal D^{-1}\|T_n(\beta)\|^m\le Z_{n,m}(\beta)\le d^{2n}\|T_n(\beta)\|^m$. Take $C_n=\max(\log\mathcal D,2n\log d)$.
>
> **⟨2⟩2.** $P_{n,m}$ is smooth and convex, and $P_n$ is convex.
>
> **Proof.** $T_n(\beta)$ is positive definite and smooth. Put $M(\beta)=\prod_jB_j^{\beta_j/2}A_{\rm tot}^{1/2}$. Then $T_n(\frac{\beta+\beta'}2)=M(\beta)^*M(\beta')\ge0$ and $\operatorname{Tr}(M(\beta)^*M(\beta))^m=\operatorname{Tr}T_n(\beta)^m$. Hölder's inequality for the Schatten norm of order $2m$ in each sector and Cauchy–Schwarz over the positive weights give $Z_{n,m}(\frac{\beta+\beta'}2)^2\le Z_{n,m}(\beta)Z_{n,m}(\beta')$. A continuous midpoint convex function is convex. By ⟨2⟩1 $P_n$ is a pointwise limit of convex functions.
>
> **⟨2⟩3.** $\partial_jP_{n,m}=\mathfrak t(V_j\widehat T^m)/\mathfrak t(\widehat T^m)$, and (3) holds.
>
> **Proof.** By cyclicity $Z_{n,m}=\mathfrak t(\widehat T^m)$. Since the $V_j$ commute, $\partial_j\widehat T=\frac12(V_j\widehat T+\widehat TV_j)$, which gives the first formula. Put $\tau_a=\mathfrak t(V_j\widehat T^aV_k\widehat T^{m-a})$. Differentiating $\mathfrak t(V_j\widehat T^m)$ in direction $k$ gives $\frac12\sum_{a=0}^{m-1}(\tau_a+\tau_{a+1})$. Here $\tau_0=\tau_m$ by $[V_j,V_k]=0$, so the sum is $\sum_{a=0}^{m-1}\tau_a$. The derivative of $\mathfrak t(\widehat T^m)$ is $m\,\mathfrak t(V_k\widehat T^m)$.
>
> **⟨2⟩4. QED.**
>
> **Proof.** $\widehat T^m\ge0$ and $-\log\|B^{-1}\|\le V_j\le\log\|B\|$ bound the first derivative in ⟨2⟩3.

**⟨1⟩3.** (iii) holds.

**Proof.** For Hermitian $C_j$ and even $n$, $|\operatorname{Tr}\prod_jC_j|\le\prod_j(\operatorname{Tr}|C_j|^n)^{1/n}=\prod_j(\operatorname{Tr}C_j^n)^{1/n}$. Apply this to (2) and take $\frac1m\log$. The limit $m\to\infty$ at fixed $n,\beta$ gives the second claim by ⟨1⟩2. For even $n,l$, $\operatorname{Tr}|R|^{n+l}\le\operatorname{Tr}|R|^n\operatorname{Tr}|R|^l$ with $R=R_m(s)$ gives the third in the same way.

**⟨1⟩4.** (iv) holds.

> **⟨2⟩1.** The action of $\operatorname{End}(u^{2n})$ on $\mathcal K_n$ by postcomposition is faithful, hence isometric.
>
> **Proof.** By (I3) every simple summand of $u^{2n}$ occurs in some $a_p$. A nonzero $X$ is nonzero on some simple summand, so it acts nontrivially. A faithful representation of a finite-dimensional $C^*$-algebra by adjoint-preserving maps is isometric.
>
> **⟨2⟩2.** For $X\in\operatorname{End}(U)$ and $X'\in\operatorname{End}(U')$ positive and nonzero, $\|X\otimes X'\|=\|X\|\,\|X'\|$.
>
> **Proof.** The commuting operators $X\otimes1$ and $1\otimes X'$ have joint top projection $q\otimes q'$, with $q,q'$ the top projections. It is nonzero since its trace is $d_qd_{q'}>0$.
>
> **⟨2⟩3. QED.**
>
> **Proof.** Move the seam to an erased edge by A1. This is unitary. Now every gate acts by postcomposition, and $T_n(\beta)$ is the tensor product of the open words of the arcs. Use ⟨2⟩1–2. With one erased edge there is one arc of $n$ cells, which identifies $O_n$ with the open word of $n$ cells. For $n=1$ this word is $A$.

**⟨1⟩5. QED.**

**Proof.** Steps ⟨1⟩1–4.

## 2. DR1. Erasing two gates

**Inputs.** (P), DR0.

**Notation.** For $N\ge2$, $1\le j\le N-1$ and $v,z\in[0,1]$ put $\beta^{N,j}(v,z)=\mathbf1-(1-v)e_0-(1-z)e_j\in\mathbb R^N$ and
$$
 X_{N,j}=P_N(\mathbf1)-P_N(\mathbf1-e_0)-P_N(\mathbf1-e_j)+P_N(\mathbf1-e_0-e_j),\qquad X_n=X_{2n,n}.
$$

**Output DR1.** *(i) (Sizes.) $f=\lim\Lambda_n/n=\inf\Lambda_n/n$ is finite. $a_n=\Lambda_n-nf$ and $b_n=O_n-nf$ are convex and nonincreasing in $n\ge1$. Moreover $a_n\ge0$ and $-\log\|B\|\le b_n-a_n\le\log\|B^{-1}\|$. So $a_\infty=\lim a_n$ and $b_\infty=\lim b_n$ are finite.*

*(ii) (Two cuts.) $X_{N,j}=a_N+b_j+b_{N-j}-2b_N\ge a_N\ge0$, and $X_{N,j}\ge X_{N,\lfloor N/2\rfloor}$. In particular $X_n=a_{2n}+2(b_n-b_{2n})\to a_\infty$.*

*(iii) (Response.) For every $N,j$*
$$
 X_{N,j}=\lim_{m\to\infty}\int_0^1\!\!\int_0^1\chi_{N,m}\big(e_0,e_j;\beta^{N,j}(v,z)\big)\,dv\,dz,\qquad
 \int_0^1\!\!\int_0^1|\chi_{N,m}(e_0,e_j;\beta^{N,j}(v,z))|\,dv\,dz\le\omega\quad(m\ge1).                         \tag{5}
$$
*(iv) (Sum over scales.) For all $n,K\ge1$, $\ 0\le\sum_{k<K}(X_{2^kn}-a_{2^{k+1}n})\le2\big(\log\|A\|+\log\|B\|-f\big)$. For a strict face the right side is at most $4\log(r/\eta)$.*

*(v) (Reduction.) Let $0<K<\infty$.*

- *(a) If $a_n\le K/n$ for $n\ge2$ and $b_n-b_\infty\le K/n$ for $n\ge1$, then $X_n\le\frac52K/n$ for $n\ge1$.*
- *(b) If $X_n\le K/n$ for $n\ge1$, then $a_n\le3K/n$ for $n\ge2$, $b_n-b_\infty\le K/n$ for $n\ge1$, and*
$$
 \sum_{j\in\mathbb Z,\ N/4\le j\le3N/4}X_{N,j}\le\tfrac{33}4K\qquad(N\ge4).                                      \tag{6}
$$
- *(c) If the sums in (6) are at most $K$ for all even $N\ge4$, then $X_n\le\max(K,\omega)/n$ for $n\ge1$.*
- *(d) $a_n\le2\Lambda_n-\Lambda_{2n}\le2a_n$ for every $n\ge1$.*

*All constants are explicit, so (a)–(d) hold uniformly over any class of pairs with (P) on which $K$ and $\omega$ are uniform.*

**⟨1⟩1.** (i) holds.

> **⟨2⟩1.** $n\mapsto\Lambda_n$ and $n\mapsto O_n$ are convex on $n\ge1$, and $\Lambda_{n+l}\le\Lambda_n+\Lambda_l$.
>
> **Proof.** Fix $m$ and put $R_1=R_m(1)\ge0$, $R_0=R_m(0)\ge0$ by DR0(i). By (2) $Z_{n,m}(\mathbf1)=\operatorname{Tr}R_1^n$ and $Z_{n,m}(\mathbf1-e_0)=\operatorname{Tr}R_0R_1^{n-1}$. In an eigenbasis of $R_1$ both are sums $\sum_iw_iE_i^{n}$ and $\sum_iw'_iE_i^{n-1}$ with nonnegative $w_i,w'_i,E_i$. Cauchy–Schwarz gives log convexity on $n\ge1$. Also $\operatorname{Tr}R_1^{n+l}\le\operatorname{Tr}R_1^n\operatorname{Tr}R_1^l$. Apply $\frac1m\log$ and let $m\to\infty$ at fixed sizes by DR0(ii).
>
> **⟨2⟩2.** $f$ is finite, $f=\inf\Lambda_n/n$, $a_n\ge0$, and the bounds on $b_n-a_n$ hold.
>
> **Proof.** Fekete's lemma applies to ⟨2⟩1, and $T_n(\mathbf1)\ge(\|A^{-1}\|\|B^{-1}\|)^{-n}1$ bounds $\Lambda_n/n$ below. The $B_j$ commute and $B_0/\|B\|\le1\le\|B^{-1}\|B_0$, so $T_n(\mathbf1)/\|B\|\le T_n(\mathbf1-e_0)\le\|B^{-1}\|T_n(\mathbf1)$.
>
> **⟨2⟩3. QED.**
>
> **Proof.** $a_n$ and $b_n$ are convex by ⟨2⟩1 and are $o(n)$ by ⟨2⟩2. A positive increment of a convex sequence persists, against $o(n)$. So both are nonincreasing. They are bounded below by $0$ and $-\log\|B\|$.

**⟨1⟩2.** (ii) holds.

**Proof.** By rotation $P_N(\mathbf1-e_j)=O_N$. DR0(iv) gives $X_{N,j}=\Lambda_N-2O_N+O_j+O_{N-j}$, and the terms with $f$ cancel. $b_j,b_{N-j}\ge b_N$ and $a_N\ge0$ by ⟨1⟩1. The function $j\mapsto b_j+b_{N-j}$ is convex and symmetric about $N/2$, so it is least at $\lfloor N/2\rfloor$. Both limits exist by ⟨1⟩1.

**⟨1⟩3.** (iii) holds.

**Proof.** For fixed $m$ the integral over the square is the sum of the four signed corner values of $P_{N,m}$, since $P_{N,m}$ is smooth. By DR0(ii) it differs from $X_{N,j}$ by at most $4C_N/m$. The Hessian of $P_{N,m}$ is positive semidefinite, so $|\chi(e_0,e_j)|\le\frac12(\chi(e_0,e_0)+\chi(e_j,e_j))$. At fixed $z$, $\int_0^1\chi(e_0,e_0)\,dv$ is an increment of $\partial_0P_{N,m}$, at most $\omega$ by DR0(ii). The same holds for $e_j$ at fixed $v$.

**⟨1⟩4.** (iv) holds.

**Proof.** By ⟨1⟩2 the sum telescopes to $2(b_n-b_{2^Kn})$, which is nonnegative and at most $2(b_1+\log\|B\|)$ by ⟨1⟩1. $b_1=\log\|A\|-f$ by DR0(iv). For a strict face $T_n(\mathbf1)\ge\eta^{2n}$, so $f\ge2\log\eta$.

**⟨1⟩5.** (v) holds.

> **⟨2⟩1.** (a) and (d) hold.
>
> **Proof.** $X_n=a_{2n}+2(b_n-b_{2n})\le\frac K{2n}+\frac{2K}n$. For (d), $2\Lambda_n-\Lambda_{2n}=2a_n-a_{2n}$ and $0\le a_{2n}\le a_n$.
>
> **⟨2⟩2.** Under (b) the bounds on $a_n$ and $b_n$ hold.
>
> **Proof.** By ⟨1⟩2 $a_{2n}\le X_n\le K/n$. So $a_k\le2K/k$ for even $k$, and $a_k\le a_{k-1}\le2K/(k-1)\le3K/k$ for odd $k\ge3$. Also $b_n-b_\infty=\sum_{k\ge0}(b_{2^kn}-b_{2^{k+1}n})\le\frac12\sum_kX_{2^kn}\le K/n$.
>
> **⟨2⟩3.** Under (b) equation (6) holds.
>
> **Proof.** Let $k=\lceil N/4\rceil$. For $N/4\le j\le3N/4$ both $j$ and $N-j$ are at least $k$. By ⟨2⟩2 $X_{N,j}\le a_N+2(b_k-b_\infty)\le\frac{3K}N+\frac{8K}N$. There are at most $N/2+1\le3N/4$ such $j$.
>
> **⟨2⟩4.** (c) holds.
>
> **Proof.** Let $N=2n\ge4$. The interval $[n/2,3n/2]$ contains at least $n$ integers $j$, and $X_{N,j}\ge X_n$ for each by ⟨1⟩2. So $nX_n\le K$. For $n=1$ use $X_1\le\omega$ from (5).
>
> **⟨2⟩5. QED.**
>
> **Proof.** Steps ⟨2⟩1–4. No other property of the pair was used.

**⟨1⟩6. QED.**

**Proof.** Steps ⟨1⟩1–5.

## 3. DR2. Two infinitesimal marks in a uniform background

**Inputs.** (P), DR0. $N\ge4$ is even, $m\ge1$, $s\in\mathbb R$.

**Notation.** $c(j)=c_{N,m}(j;s)=\partial_0\partial_jP_{N,m}(s\mathbf1)$ for $j\in\mathbb Z/N$, and $\Gamma=\Gamma_{N,m}(s)=\sum_{j\in\mathbb Z/N}c(j)$.

**Output DR2.** *(i) (One background.) $\Gamma=\frac1N\frac{d^2}{ds^2}P_{N,m}(s\mathbf1)\ge0$, and for every $m\ge1$ and every $s\in\mathbb R$*
$$
 c_{N,m}(j;s)\le\frac{\Gamma_{N,m}(s)}{2j}\qquad(1\le j\le N/2).                                              \tag{7}
$$
*(ii) (Mean over backgrounds.) For all $s_0<s_1$, $m\ge1$ and $1\le j\le N/2$*
$$
 \int_{s_0}^{s_1}\Gamma_{N,m}(s)\,ds\le\omega,\qquad \int_{s_0}^{s_1}c_{N,m}(j;s)\,ds\le\frac\omega{2j}.          \tag{8}
$$
*(iii) (Signs.) If $S(B^s)\ge0$, in particular at $s=1$, then $0\le c(j+1)\le c(j)$ for $1\le j<N/2$. For every $s\in\mathbb R$, $c(j)\ge0$ at odd $j$.*

*(iv) (Signed sums.) For every $s$ and every set $J$ of integers in $[N/4,3N/4]$, $\sum_{j\in J}c(j)\le\frac32\Gamma$. So its integral over $s_0<s<s_1$ is at most $\frac32\omega$.*

*(v) (From a mean to single backgrounds.) Let $I$ be an interval with $0<|I|<\infty$ and let $0<\theta<1$. For given $N,m$ the set of $s\in I$ with $\Gamma_{N,m}(s)>\omega/(\theta|I|)$ has measure at most $\theta|I|$. For every sequence $(N_i,m_i)$, $\liminf_i\Gamma_{N_i,m_i}(s)<\infty$ for almost every $s$.*

**⟨1⟩1.** The matrix $(c(j-k))_{j,k}$ is a real symmetric positive semidefinite circulant. So $c(j)=c(N-j)$, $\Gamma\ge0$ and $\sum_{j\ {\rm odd}}c(j)\le\frac12\Gamma$. Also $\Gamma=\frac1N\frac{d^2}{ds^2}P_{N,m}(s\mathbf1)$.

**Proof.** It is the Hessian of $P_{N,m}$ at $s\mathbf1$, positive by DR0(ii) and invariant under rotation. The vectors $(1)_j$ and $((-1)^j)_j$ are eigenvectors since $N$ is even, with eigenvalues $\Gamma\ge0$ and $\sum_j(-1)^jc(j)\ge0$. Half the difference of the two is the sum over odd $j$. The second derivative along $\mathbf1$ is $\sum_{j,k}c(j-k)=N\Gamma$.

**⟨1⟩2.** Put $R=R_m(s)$, $R'=\frac d{ds}R_m(s)$ and $\zeta=\operatorname{Tr}R^N$. For $1\le j\le N-1$
$$
 m\,c(j)=w(j)-\Big(\frac{\operatorname{Tr}R'R^{N-1}}\zeta\Big)^2,\qquad
 w(j)=\frac{\operatorname{Tr}R'R^{j-1}R'R^{N-j-1}}\zeta=\frac1\zeta\sum_{E,E'}|R'_{EE'}|^2E^{j-1}E'^{\,N-j-1},
$$
in an orthonormal eigenbasis of $R$ with eigenvalues $E,E'$ and $0^0=1$.

**Proof.** Differentiate $\frac1m\log$ of (2) in $\beta_0$ and $\beta_j$, $j\ne0$. $R$ and $R'$ are Hermitian by DR0(i), and $\zeta=Z_{N,m}(s\mathbf1)>0$.

**⟨1⟩3.** If $i$ is odd, $1\le j\le N/2$ and $i\in[1,j]\cup[N-j,N-1]$, then $c(j)\le c(i)$. If $R\ge0$ this holds for all such $i$.

**Proof.** Put $M=N-2$. For $x,y\ge0$ the function $t\mapsto x^ty^{M-t}+x^{M-t}y^t$ is convex on $[0,M]$ and symmetric about $M/2$, so at integers it is larger the farther $t$ is from $M/2$. This also holds with $0^0=1$, by continuity in $x,y$ at fixed integer exponents. Since $|R'_{EE'}|^2$ is symmetric, $w(j)\le\frac1{2\zeta}\sum|R'_{EE'}|^2\big(|E|^{j-1}|E'|^{N-j-1}+|E|^{N-j-1}|E'|^{j-1}\big)$. This is at most the same expression with $i$ for $j$. For odd $i$ the exponents $i-1$ and $N-i-1$ are even, so the absolute values may be dropped and the result is $w(i)$. If $R\ge0$ there are no absolute values.

**⟨1⟩4.** $c(i)\ge0$ for odd $i$. If $R\ge0$ then $c(i)\ge0$ for all $1\le i\le N-1$.

**Proof.** In these cases $\langle X,Y\rangle=\operatorname{Tr}X^*R^{i-1}YR^{N-i-1}$ is a positive semidefinite form. Cauchy–Schwarz for $X=R'$, $Y=R$ gives $(\operatorname{Tr}R'R^{N-1})^2\le\operatorname{Tr}(R'R^{i-1}R'R^{N-i-1})\,\zeta$.

**⟨1⟩5.** (i) and (iii) hold.

**Proof.** The set $[1,j]\cup[N-j,N-1]$ contains at least $j$ odd integers. For $j<N/2$ the two parts are disjoint and are exchanged by $i\mapsto N-i$, which preserves parity, so there are $2\lceil j/2\rceil$. For $j=N/2$ the set is $[1,N-1]$ and there are $N/2$. If $c(j)>0$, then $j\,c(j)\le\sum_{i\ {\rm odd}}c(i)\le\frac12\Gamma$ by ⟨1⟩3, ⟨1⟩4 and ⟨1⟩1. If $c(j)\le0$, then (7) holds since $\Gamma\ge0$. This proves (i). (iii) is ⟨1⟩3 with $R\ge0$ from DR0(i), and ⟨1⟩4.

**⟨1⟩6.** (ii), (iv) and (v) hold.

**Proof.** By ⟨1⟩1 and rotation $\Gamma=\frac d{ds}\big(\partial_0P_{N,m}(s\mathbf1)\big)$. Its integral is an increment of $\partial_0P_{N,m}$, at most $\omega$ by DR0(ii). Integrate (7). For (iv), $c(j)=c(N-j)\le2\Gamma/N$ for $N/4\le j\le3N/4$ by (7), and $|J|\le N/2+1\le3N/4$. The first part of (v) is Chebyshev's inequality for $\Gamma\ge0$. The second is Fatou's lemma on bounded intervals, with (8).

**⟨1⟩7. QED.**

**Proof.** Steps ⟨1⟩1–6. All statements are at finite $m$. No largest eigenvalue is differentiated.

## 4. DR3. Profiles, and bounds at two finite sizes

**Inputs.** (P), DR0, DR1(i). In (i)–(iii) $n\ge4$ is even.

**Notation.** $D_n(\beta)=\frac1n\sum_jL_n(\beta_j)-P_n(\beta)$, and $D_{n,m}$ is the same with $P_{n,m}$. Both are nonnegative by (4). For $\beta\in[0,1]^n$ and $0\le v\le z\le1$ let $\beta^{[v,z]}_j=\min(z,\max(v,\beta_j))$, and let $\mathbf1_{\{\beta>z\}}$, $\mathbf1_{\{\beta<v\}}$ be the indicator vectors of the edges with $\beta_j>z$, $\beta_j<v$.

**Output DR3.** *(i) (Price of a cut.) If $\beta$ has at least one zero and at least $\alpha n$ entries equal to $1$, $\alpha>0$, then $0\le2\Lambda_n-\Lambda_{2n}\le2D_n(\beta)/\alpha$.*

*(ii) (Exact cost.) For $\beta\in[0,1]^n$*
$$
 D_{n,m}(\beta)=\int_0^1\!\!\int_0^z\chi_{n,m}\big(\mathbf1_{\{\beta>z\}},\mathbf1_{\{\beta<v\}};\beta^{[v,z]}\big)\,dv\,dz,\qquad D_n(\beta)=\lim_{m\to\infty}D_{n,m}(\beta).                                  \tag{9}
$$
*(iii) (Two sufficient conditions.) Let $\delta(j,k)$ be the cyclic distance and $\beta_j=\min(1,4\delta(0,j)/n)$. Each of the following, for one sequence $m\to\infty$ that may depend on the pair and on $n$, bounds $n(2\Lambda_n-\Lambda_{2n})$.*

- *(A) $\chi_{n,m}(\mathbf1_{\{\beta>z\}},\mathbf1_{\{\beta<v\}};\beta^{[v,z]})\le g(n(z-v))$ for almost all $v<z$, with $g\ge0$ integrable on $[0,\infty)$. The bound is $4\|g\|_1$. For $g(x)=C/(1+x)$ it is $4C\log(1+n)$.*
- *(B) $\frac1n\sum_{j\ne k}\delta(j,k)^2\operatorname{ess\,sup}_{v<z}[\chi_{n,m}(e_j,e_k;\beta^{[v,z]})]_+\le L$. The bound is $32L$.*

*(iv) (Two sizes.) For $s\ge0$ let $f(s)=\lim L_l(s)/l$ over even $l$. The limit is the infimum, $f$ is convex, $f(0)=\log\|A\|$ and $f(1)=f$. For $n\ge2$*
$$
 0\le a_n\le f(0)-2f(1)+f(2).                                                                                 \tag{10}
$$
*Hence for $n\ge3$ and even $l\ge2$ the bulk value satisfies*
$$
 \frac{\Lambda_n-\log\|A\|-L_l(2)/l}{n-2}\le f\le\frac{\Lambda_n}n .                                            \tag{11}
$$
*(v) (Blocks.) Let $A=B=F=S(F)>0$, with $f$ and $a_n$ those of this face. Let $G_b\in\operatorname{End}(u^bu^b)$ be the diamond of $b\times b$ gates $F$. Then $G_b=S(G_b)>0$ for the nested cup. Let $f_b(\cdot)$ be the function of (iv) for $A=B=G_b$, and $x_b=\log\|G_b\|-\frac12b^2f$, $y_b=f_b(2)-\frac32b^2f$. For $b\ge1$ and $n\ge2$*
$$
 0\le b\,a_{nb}\le x_b+y_b,\qquad x_{2b}\le x_b+y_b .                                                          \tag{12}
$$

**⟨1⟩1.** (i) holds.

**Proof.** Erase an edge with $\beta_j=0$. By DR0(iv) $2P_n(\beta)=P_{2n}(\beta,\beta)$, since the repeated profile consists of two copies of the same open word up to a rotation. Thus
$$
 2D_n(\beta)-D_{2n}(\beta,\beta)=\frac1n\sum_j\big(2L_n(\beta_j)-L_{2n}(\beta_j)\big).
$$
Every summand is nonnegative by (4) and $D_{2n}\ge0$. Keep the summands with $\beta_j=1$.

**⟨1⟩2.** (ii) holds.

> **⟨2⟩1.** Write $P=P_{n,m}$. For almost every $z$, $\int_0^z\chi(\mathbf1_{\{\beta>z\}},\mathbf1_{\{\beta<v\}};\beta^{[v,z]})dv=\sum_{\beta_j>z}\big(\partial_jP(z\mathbf1)-\partial_jP(\beta^{[0,z]})\big)$.
>
> **Proof.** $v\mapsto\beta^{[v,z]}$ is continuous and piecewise linear with derivative $\mathbf1_{\{\beta<v\}}$ except at finitely many $v$, and $\beta^{[z,z]}=z\mathbf1$. $P$ is smooth.
>
> **⟨2⟩2. QED.**
>
> **Proof.** By rotation $\partial_jP(z\mathbf1)=\frac1n\frac d{dz}P(z\mathbf1)$, so the first term integrates to $\frac1n\sum_jP(\beta_j\mathbf1)-P(0)$. Since $\frac d{dz}P(\beta^{[0,z]})=\sum_{\beta_j>z}\partial_jP(\beta^{[0,z]})$ for almost every $z$, the second integrates to $P(\beta)-P(0)$. The limit is taken after the integration, by DR0(ii).

**⟨1⟩3.** (iii) holds.

**Proof.** At most $n/2$ edges have $\delta(0,j)<n/4$. There are $2q-1$ if $n=4q$ and $2q+1$ if $n=4q+2$. So (i) applies with $\alpha=\frac12$ and $n(2\Lambda_n-\Lambda_{2n})\le4nD_n(\beta)$. Under (A) the inner integral in (9) is at most $\frac1n\int_0^ng$. Under (B) expand $\chi$ in pairs $j\ne k$. A pair contributes only for $\beta_k<v<z<\beta_j$, an area $\frac12(\beta_j-\beta_k)_+^2\le8\delta(j,k)^2/n^2$. So $D_{n,m}\le8L/n$. Let $m\to\infty$ along the given sequence.

**⟨1⟩4.** The first statements of (iv) hold.

**Proof.** By (4) $L_l(s)$ is subadditive on even $l$, and it is bounded below by $l$ times a constant as in DR1 ⟨1⟩1. Fekete's lemma gives the limit and the infimum. $L_l$ is convex by DR0(ii). $L_l(0)=l\log\|A\|$ by DR0(iv).

**⟨1⟩5.** Let $w_n(s)$ be the logarithm of the norm of the open word of $n$ cells with all $n-1$ inner powers equal to $s\ge0$. Then $w_n(s)\le(n-1)f(s)+f(0)$ for $n\ge2$.

**Proof.** On a ring of even $l>n$ cells give the power $s$ to $n-1$ consecutive edges and $0$ to the other $l-n+1$. By DR0(iv) and (4), $w_n(s)+(l-n)f(0)\le\frac{n-1}lL_l(s)+(l-n+1)f(0)$. Let $l\to\infty$.

**⟨1⟩6.** (10) and (11) hold.

**Proof.** Put $s=\frac n{n-1}$ and $\beta=(0,s,\dots,s)\in\mathbb R^n$, of mean one. $P_n$ is convex and invariant under rotation, so averaging over rotations gives $\Lambda_n\le P_n(\beta)=w_n(s)\le(n-1)f(s)+f(0)$ by DR0(iv) and ⟨1⟩5. Since $s=1+\frac1{n-1}\in[1,2]$, convexity gives $(n-1)f(s)\le(n-2)f(1)+f(2)$. Subtract $nf(1)$. For (11) use $f(2)\le L_l(2)/l$ and DR1(i).

**⟨1⟩7.** (v) holds.

> **⟨2⟩1.** $G_b=S(G_b)>0$, and $(G_b,G_b)$ satisfies (P) on the strand $u^b$ with the nested cup.
>
> **Proof.** The rows of the diamond have $1,\dots,b,\dots,1$ gates. So $G_b=W^*F^{\otimes b}W$ with $W$ the product of the first $b-1$ rows, which is invertible. The nested cup is symmetric, and the turn for it rotates the diagram by a quarter turn. This maps the square of gates to itself and replaces $F$ by $S(F)=F$.
>
> **⟨2⟩2.** The gates of $F$ on $nb$ cells and $mb$ periods are partitioned into diamonds $G_b$. These form the checkerboard on $n$ cells and $m$ periods, with $b$ parallel strands on each coarse edge.
>
> **Proof.** Put the gates at $(i,j)$, $i+j$ even, on the torus with periods $(2nb,0)$ and $(0,2mb)$, and set $p=\frac{i+j}2$, $q=\frac{j-i}2$. The gates are the points of $\mathbb Z^2$ modulo $(nb,-nb)$ and $(mb,mb)$. The upward edges are the steps $(1,0)$ and $(0,1)$, since time is $p+q$. Take the squares $b(P,Q)+\{0,\dots,b-1\}^2$. Both periods lie in $b\mathbb Z^2$, so the squares pass to the quotient. The gates and edges inside one square are the diamond $G_b$. From each outgoing side $b$ parallel edges enter the corresponding side of the next square in the same order. The squares have the unit steps in $(P,Q)$ and the periods $(n,-n)$, $(m,m)$. This is the checkerboard with periods $(2n,0)$, $(0,2m)$.
>
> **⟨2⟩3.** $Z^{(b)}_{n,m}(\mathbf1)=Z_{nb,mb}(\mathbf1)$ for all $n,m\ge1$, where the left side is for $G_b$. So $\Lambda^{(b)}_n=b\Lambda_{nb}$, $f_b(1)=b^2f$ and $a^{(b)}_n=b\,a_{nb}$.
>
> **Proof.** Take a disk around each diamond and a strip along each bundle of $b$ strands. Replacing the diamond by the coupon $G_b$ is composition inside the disk. A cut passes a whole bundle by $L_{u^b}$, which is the product of the $b$ bends $L_u$ by [A1 item 3](../../annulus-lattice.md#2-results) with the nested cup, or by its inverse. So the replacement is valid across the seam and preserves the trace in every puncture by [A52.1 ⟨1⟩1](../../turned-ring.md#1-changing-the-direction-of-the-trace). Take the weighted sum, then $m\to\infty$ by DR0(ii) and $n\to\infty$ by DR1(i).
>
> **⟨2⟩4.** The first bound in (12) holds.
>
> **Proof.** Apply (10) to $(G_b,G_b)$. By ⟨2⟩3 the right side is $\log\|G_b\|-2b^2f+f_b(2)=x_b+y_b$.
>
> **⟨2⟩5. QED.**
>
> **Proof.** With $M=1\otimes G_b\otimes1$ one has $G_{2b}=M(G_b\otimes G_b)M$, of the same norm as $(G_b\otimes G_b)^{1/2}M^2(G_b\otimes G_b)^{1/2}$. This is the open word of two cells with inner power $2$. By ⟨1⟩5 $\log\|G_{2b}\|\le f_b(2)+f_b(0)=x_b+y_b+2b^2f$. Subtract $\frac12(2b)^2f$.

**⟨1⟩8. QED.**

**Proof.** Steps ⟨1⟩1–7.

## 5. DR4. The estimate for infinitesimal marks does not extend with its constant

**Inputs.** $\mathcal C$ is nontrivial, and $u$ is as in [PR158 §2](../charged-fold/square.md#2-sharpness-when-a-fixed-involution-implements-the-turn), so $d>1$. Take from there $v=u\oplus u$, its cup $R_v=R_0+R_1$, the exchange $U$ of the two copies, the face $F^\sharp=P_0\otimes P_0+R_1R_1^*$ and Output T: $S(F^\sharp)=(U\otimes U)F^\sharp(U\otimes U)^*$, and the top eigenvalue is $d^2$ at all even sizes at least four. For $\eta>0$ put
$$
 F_\eta=F^\sharp+\eta(1+R_vR_v^*)\in\operatorname{End}(vv).
$$

**Output DR4.** *$A=B=F_\eta$ satisfies (P) on the strand $v$, with $\log\frac1\eta\le\omega\le\log\frac{d+\eta(1+2d)}\eta$. So DR0–DR2 apply, and (8) holds with this $\omega$. But*
$$
 X_n\ge a_{2n}\ge\log d\qquad\text{for }2\le n\le\frac{\log d}{512\,d^2\eta}.                                     \tag{13}
$$
*Hence, if $\eta\le\frac{\log d}{1024d^2}$ and $X_n\le K/n$ for all $n\ge1$, or $a_{2n}\le K/n$ for all $n\ge1$, then $K\ge\frac{(\log d)^2}{1024\,d^2\,\eta}$. So under (P) alone neither bound can hold with $K$ a function of $\mathcal C,u$ and $\omega$ that is $o(e^{\omega})$ as $\omega\to\infty$. In particular $K$ cannot be a constant multiple of $\omega$, as in (8).*

*The turn of $F_\eta$ holds only up to $U$. $F_\eta$ is not a strict face, and nothing is said about strict faces.*

**⟨1⟩1.** (P) and the bound on $\omega$ hold.

**Proof.** $F^\sharp\ge0$, so $F_\eta\ge\eta1$. By (1) $S(1+R_vR_v^*)=1+R_vR_v^*$, which commutes with $U\otimes U$ since $(U\otimes U)R_v=R_v$. So $S(F_\eta)=(U\otimes U)F_\eta(U\otimes U)^*>0$. The two terms of $F^\sharp$ are orthogonal of norms $1$ and $d$, and $\|R_vR_v^*\|=2d$. So $\|F_\eta\|\le d+\eta(1+2d)$ and $\|F_\eta\|\ge1$. On the range of $P_0\otimes P_1$ both $F^\sharp$ and $R_v^*$ vanish and $F_\eta=\eta$, so $\|F_\eta^{-1}\|=1/\eta$. Hence $\log\frac1\eta\le\omega$.

**⟨1⟩2.** For all $n,m\ge1$, $Z_{n,m}(\mathbf1)\le2\,d^{\,2n+2m}(1+128d^2\eta)^{2nm}$ for $A=B=F_\eta$.

> **⟨2⟩1.** $Z_{n,m}(\mathbf1)$ is a sum over sets $S$ of vertices of the checkerboard, colourings of its edges by $\{0,1\}$ and pairings, with weight $\eta^{|S|}$ and the value $\mathcal D^{-1}\sum_pd_pf_p$ of a disjoint union of simple closed curves labelled $u$. At a vertex outside $S$ all four edges have one colour. If it is $0$ the lower left leg is joined to the upper left one and the lower right leg to the upper right one. If it is $1$ the two lower legs are joined and the two upper legs are joined. At a vertex of $S$ either pairing occurs. The colour is constant along each curve.
>
> **Proof.** Insert $1=P_0+P_1$ on each of the $4nm$ edges. Expand $F_\eta$ at each of the $2nm$ vertices. $P_0\otimes P_0$ and $R_1R_1^*$ give the vertices outside $S$. In $S$, $1=\sum_{a,b}P_a\otimes P_b$ and $R_vR_v^*=\sum_{a,b}R_aR_b^*$ give the two pairings.
>
> **⟨2⟩2.** For given $S$ there are at most $2\cdot2^{7|S|}$ colourings with pairings.
>
> **Proof.** The vertices and edges form a connected multigraph of degree four, with distinct edges for all $n,m\ge1$ by (I1). Small tori may have parallel edges. For $S=\emptyset$ there are two colourings and no choice of pairing. Let $S\ne\emptyset$. The colour is constant on each component of the graph with $S$ removed, together with the edges from it to $S$. Each component has an edge to $S$, so there are at most $4|S|$ components. At most $2|S|$ edges have both ends in $S$. There are two pairings at each vertex of $S$.
>
> **⟨2⟩3.** At most $2|S|$ of the curves are contractible.
>
> **Proof.** A curve that avoids $S$ has one colour $c$ and always meets the pairing of that colour. Lift it to the plane in the coordinates of (I1). If $c=0$ it moves monotonically in time and alternates between two adjacent columns. If $c=1$ it moves monotonically in space and alternates between two adjacent rows. It closes after one full period, so its winding is not zero and it is not contractible. Each vertex of $S$ lies on at most two curves.
>
> **⟨2⟩4.** The value of a configuration has modulus at most $d^{2|S|+2n+2m}$.
>
> **Proof.** Remove the contractible curves from the inside out. Each gives a factor $d$ by the zigzags and $R^*R=d$, with the cuts moved off its disk by [A52.1 ⟨1⟩1](../../turned-ring.md#1-changing-the-direction-of-the-trace). If nothing remains, the value is $1$ by (I3) with $X=1$. Otherwise there remain $k\ge1$ disjoint noncontractible simple curves. They are parallel, with one primitive winding, by the classification of curves used in [A47.2](../../torus-words.md#2-the-remaining-graph). Let $\alpha$ be their winding in time.
>
> Let $\alpha\ne0$. Since $u$ is symmetrically self-dual, orient the curves upwards and straighten them. As in [A47.3 ⟨1⟩1 / ⟨2⟩1–2](../../torus-words.md#3-the-winding-estimate), $f_p$ is then the trace of a product of unitary bends and their inverses on $\operatorname{Hom}(a_p,u^{k|\alpha|})$, whatever the winding in space. So $|f_p|$ is at most the dimension of this space, and the value is at most $d^{k|\alpha|}$ by (I3). A horizontal slice of the original diagram crosses $2n$ edges and meets each curve at least $|\alpha|$ times. So $k|\alpha|\le2n$.
>
> Let $\alpha=0$. Then the curves wind once in space. In the turned reading they are $k$ vertical circles, so by (I2) the value is $\dim\operatorname{Hom}(1,u^k)\le d^k$. A vertical slice crosses $2m$ edges, so $k\le2m$. Use ⟨2⟩3 and $d>1$ in both cases.
>
> **⟨2⟩5. QED.**
>
> **Proof.** The sum is at most $\sum_S\eta^{|S|}\,2\cdot2^{7|S|}d^{2|S|}d^{2n+2m}$ with $S$ ranging over subsets of $2nm$ vertices.

**⟨1⟩3.** $f(F_\eta)\le256\,d^2\eta$.

**Proof.** Take $\frac1m\log$ in ⟨1⟩2 and let $m\to\infty$, so $\Lambda_n(F_\eta)\le2\log d+2n\log(1+128d^2\eta)$. Divide by $n$ and let $n\to\infty$.

**⟨1⟩4.** $\Lambda_n(F_\eta)\ge2\log d$ for even $n\ge4$.

**Proof.** The norm of $A_{\rm tot}^{1/2}B_{\rm tot}A_{\rm tot}^{1/2}$ equals that of $B_{\rm tot}^{1/2}A_{\rm tot}B_{\rm tot}^{1/2}$, so it is monotone in each of the positive operators $A_{\rm tot},B_{\rm tot}$. Products of commuting positive gates are monotone in the gates, and $F_\eta\ge F^\sharp\ge0$. Use Output T.

**⟨1⟩5. QED.**

**Proof.** By ⟨1⟩3–4 $a_{2n}\ge2\log d-512\,n\,d^2\eta$ for $n\ge2$, and $X_n\ge a_{2n}$ by DR1(ii). This gives (13). Let $n=\lfloor\frac{\log d}{512d^2\eta}\rfloor\ge2$. Then $K\ge n\log d\ge\frac{(\log d)^2}{1024d^2\eta}$. By ⟨1⟩1 $\omega\to\infty$ as $\eta\to0$, and $\eta^{-1}\ge\frac{e^\omega-1-2d}d$.
