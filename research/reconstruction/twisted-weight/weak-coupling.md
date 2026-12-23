# Can weak charged couplings make a neutral background carry a light charge?

*23 December 2026. PR171, second part (TW2.1–TW2.4, TW3.1–TW3.2), by Claude Opus 5.6. [Guide and status](README.md) · [The twist inequality](twist-inequality.md)*

**Question.** Take a self-turned positive rule on neutral multiplicity only and add a small self-turned charged coupling. Can a charge with nontrivial twist come down in energy, if the neutral background is critical or the dimensions are large?

**Answer.** Not for a coupling of relative operator norm at most $10^{-3}$. Every charge $p$ with $\operatorname{Hom}(Fp,1)=0$ then has $\lVert T_{p,n}\rVert\le0.27\,\lambda_n$ at every even $n\ge4$. The constant does not depend on the category, the dimensions, the multiplicities or the background. In the same interval the joint test of PR151 fails. Nothing is claimed for larger couplings.

## 1. Setting

$\mathcal C$, $p$, $d_p$, $\mathcal D$, $C$, $\theta_p$, $Z_p$, $J$, $\lambda_n$, $Q_n$ and $\ell_p$ are as in [§1 of the first part](twist-inequality.md#1-setting). $Z_p$ is an ordinary trace and $J=\sum_pd_pZ_p$. Put
$$
 \mathfrak S=\{p\in\operatorname{Irr}Z(\mathcal C):\operatorname{Hom}(Fp,1)=0\},\qquad W(n,m)=\sum_{p\in\mathfrak S}d_pZ_p(n,m).
$$

**The strand.** $u=\mathcal V\oplus w$ with $\mathcal V=1\otimes V$, $V$ a Hilbert space of finite dimension $v\ge1$, and $w\ne0$ any object. **$w$ may contain further copies of the unit and any multiplicities.** $u$ is symmetrically self-dual with a standard cup $R=R_{\mathcal V}+R_w$ that has no mixed part, where $R_{\mathcal V}^*R_{\mathcal V}=v$ and $R_w^*R_w=d_w$. $uu$ generates $\mathcal C$. $P_0,P_1$ are the projections of $u$ onto $\mathcal V$ and $w$. So $P_0+P_1=1$, and each $P_i$ equals its own transpose under $R$.

**The rule.** $F\in\operatorname{End}(uu)$ with $F\ge0$ and $S(F)=F$ for the quarter turn $S$ normalised by $S(1)=RR^*$ ([PR10 §1](../pressure.md#1-bonds-measurements-and-the-spatial-transfer), [A24.1](../../turned-strip.md#1-the-cut)). For even $n\ge4$, $A$ and $B$ are the products of the $n$ translates of $F$ inside and across the cells on $K_{p,n}=\operatorname{Hom}(Fp,u^{2n})$, and $T_{p,n}=A^{1/2}BA^{1/2}$ as in [VR0(iv)](../vacuum-return/closed.md#1-families-of-transfers). Assume $T_n\ne0$ for every even $n\ge4$. $n,m$ are even and at least $4$ throughout.

**The checkerboard.** $\operatorname{Tr}T_{p,n}^m=\operatorname{Tr}(AB)^m$ is the trace of a torus diagram with $2nm$ coupons $F$ in $2m$ rows, alternately of type $A$ and $B$, and in $2n$ columns. It has $4nm$ edges. Each edge joins two consecutive rows and two consecutive columns. So the edges fall into $2m$ *time strips* of $2n$ edges, and also into $2n$ *space strips* of $2m$ edges. An edge shares a vertex with at most six other edges. Let $E$ be the set of edges.

**Colours.** For $x:E\to\{0,1,*\}$ let $Z_p[x]$ be the trace with $P_{x_e}$ inserted on every edge $e$, where $P_*=1$, and $J[x]=\sum_pd_pZ_p[x]$. For $i=0,1$ let $J[i]$ be $J$ with all colours equal to $i$. It is the joint trace of the rule $F_{ii}=(P_i\otimes P_i)F(P_i\otimes P_i)$. Let $\lambda_n^{(i)}\ge0$ be the norm of its joint transfer on $n$ cells. Put
$$
 r_i(m)=\Big(\frac{J[i]}J\Big)^{1/4nm},\quad \varrho(m)=6e\,r_1(m)\max\{1,r_0(m)\}^6,\quad
 \varrho_n=6e\Big(\frac{\lambda_n^{(1)}}{\lambda_n}\Big)^{\frac1{4n}}\max\Big\{1,\Big(\frac{\lambda_n^{(0)}}{\lambda_n}\Big)^{\frac1{4n}}\Big\}^6 .  \tag{1}
$$

| Imported | Used for |
|---|---|
| [A1 items 1–4](../../annulus-lattice.md#2-results) | Translates across the seam are unital star homomorphisms. Local projections move with the strands |
| [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace) with its ⟨1⟩1 | Traces of torus diagrams under isotopy and moving cuts. $\sum_pd_pf_p(D)=\mathcal D\,g_1(D)$ for every labelled diagram $D$, as $C_{1p}=d_p/\mathcal D$ by [A78.1](../../present-dimensions.md#1-the-change-of-trace-coordinates-and-double-crossings) |
| Farb–Margalit, [Prop. 1.5, p. 27](https://euclid.nmu.edu/~joshthom/teaching/ma589/farbmarg.pdf#page=44) and [Props. 1.10 and 1.11, p. 34](https://euclid.nmu.edu/~joshthom/teaching/ma589/farbmarg.pdf#page=51), with [A47.2 ⟨1⟩4](../../torus-words.md#2-the-remaining-graph) | Essential simple closed curves on the torus have primitive classes. Homotopic ones are isotopic, and the isotopy extends to the torus. A connected subsurface has an essential boundary, or lies in a disc, or has discs as its complement |
| [PR141](../../reviews/reconstruction/clock/positive-turn-confinement.md) C2 ⟨1⟩9 ⟨2⟩1 | $\operatorname{Hom}(Fp,1)\ne0$ implies $\theta_p=1$. So every twisted $p$ is in $\mathfrak S$ |
| [TW1.1](twist-inequality.md#2-the-inequality) | TW3 only |

$\mathfrak S$ is never empty. The Gauss sum $\sum_p\theta_pd_p^2=\mathcal D$ of the centre (Ng–Schauenburg, arXiv:0806.2493, [p. 8](https://arxiv.org/pdf/0806.2493#page=8)) is smaller than $\sum_pd_p^2=\mathcal D^2$, so some $p$ is twisted.

## 2. The contour bound

**Output TW2.1.** *If $\varrho(m)<1$ then*
$$
 W(n,m)\le J(n,m)\,(e^{\Sigma}-1),\qquad \Sigma=\frac{2n\,\varrho(m)^{2m}}{1-\varrho(m)} .                               \tag{2}
$$

**⟨1⟩1 (coloured Hölder bound).** For every colouring $x$
$$
 \sum_pd_p\lvert Z_p[x]\rvert\le\prod_{e\in E}J[x_e]^{1/4nm}.                                                          \tag{3}
$$

> **⟨2⟩1.** Let $X_1,\dots,X_{2m}$ be the products of the insertions in the time strips. Let $Z_p[x_j]$ denote the trace in which every time strip has the insertion $X_j$ of strip $j$. Then $Z_p[x_j]\ge0$ and $\lvert Z_p[x]\rvert\le\prod_{j=1}^{2m}Z_p[x_j]^{1/2m}$.
>
> **Proof.** Each $X_j$ is a product of commuting projections on different strands of $u^{2n}$, so $X_j=X_j^*=X_j^2$ on $K_{p,n}$. It need not commute with $A$ or $B$. By cyclicity $Z_p[x]=\operatorname{Tr}(AX_1BX_2AX_3\cdots BX_{2m})$ is the trace of the product of the $2m$ operators $A^{1/2}X_1B^{1/2}$, $B^{1/2}X_2A^{1/2}$, $A^{1/2}X_3B^{1/2}$, …, $B^{1/2}X_{2m}A^{1/2}$. Apply Hölder's inequality for ordinary traces with all exponents $2m$. For a projection $X$, $\lVert A^{1/2}XB^{1/2}\rVert_{2m}^{2m}=\operatorname{Tr}(B^{1/2}XAXB^{1/2})^m=\operatorname{Tr}(AXBX)^m$, and $\lVert B^{1/2}XA^{1/2}\rVert_{2m}^{2m}$ is the same number. It is the trace with $X$ in every time strip.
>
> **⟨2⟩2.** $\sum_pd_p\lvert Z_p[x]\rvert\le\prod_{j=1}^{2m}J[x_j]^{1/2m}$.
>
> **Proof.** By ⟨2⟩1 the left side is at most $\sum_p\prod_j(d_pZ_p[x_j])^{1/2m}$. Apply Hölder's inequality for the sum over $p$ with $2m$ exponents $2m$.
>
> **⟨2⟩3.** Let the colouring $y$ be the same in every time strip, and let $y_i$ be its colour on the $i$th strand, which is the $i$th space strip. Then $J[y]\le\prod_{i=1}^{2n}J[y_i]^{1/2n}$, with $J[y_i]$ the constant colouring.
>
> **Proof.** By A52.1 $J[y]=\mathcal D\,g_1$ for the same labelled diagram read with space as time. The turned coupon is $S(F)=F$. The turned insertions are the transposes of $P_0,P_1,1$ under $R$, which are $P_0,P_1,1$. The vertex set of the checkerboard is preserved, as in VR0(iv). So $g_1$ is a trace of the same kind on $m$ cells and $n$ steps in the unit puncture, and its $i$th time strip has the single colour $y_i$ on all its $2m$ strands. Apply ⟨2⟩1 to it at $p=1$. This gives $J[y]\le\prod_i(\mathcal D\,g_1[y_i])^{1/2n}$, and $\mathcal D\,g_1[y_i]=J[y_i]$ by A52.1 again. If the orientation of the turn makes the first turned row one of type $B$, shift the time origin.
>
> **⟨2⟩QED.** Insert ⟨2⟩3 for $y=x_j$ in ⟨2⟩2. The edge of the time strip $j$ on strand $i$ occurs with exponent $\frac1{2m}\cdot\frac1{2n}$.

**⟨1⟩2 (clusters).** For $x:E\to\{0,1\}$ a *cluster* is a maximal nonempty set of edges of colour $1$ connected through common vertices. A set of edges *winds* if it is connected and contains a closed path of nonzero winding number in time. If $p\in\mathfrak S$ and no cluster of $x$ winds, then $Z_p[x]=0$.

> **⟨2⟩1.** Some embedded closed curve $\gamma$ of class $\pm(1,0)$, the space cycle, avoids all vertices and all edges of colour $1$, and crosses the edges of colour $0$ transversally.
>
> **Proof.** Take disjoint compact connected regular neighbourhoods $N_K$ of the clusters $K$ with their vertices. The image $I_K$ of $\pi_1(N_K)$ in $\pi_1$ of the torus, $\mathbb Z^2$, lies in $\mathbb Z(1,0)$, since a loop in $N_K$ is homotopic to a closed path in $K$.
>
> *Case 1. Some $I_K\ne0$.* Suppose that every boundary curve of $N_K$ is contractible in the torus. Each bounds a disc. If one of these discs contains $N_K$ then $I_K=0$, which is excluded. Otherwise the discs lie outside the interior of $N_K$, and the torus is $N_K$ with discs attached, so $I_K=\mathbb Z^2$, which is also excluded. So some boundary curve is essential. Its class is primitive and lies in $\mathbb Z(1,0)$, so it is $\pm(1,0)$. Push it slightly off $N_K$, away from the other $N_{K'}$.
>
> *Case 2. All $I_K=0$, or there is no cluster.* An essential boundary curve of $N_K$ would give $I_K\ne0$, so all are contractible. As $I_K\ne\mathbb Z^2$, the argument of Case 1 puts each $N_K$ in a disc bounded by one of its boundary curves. The maximal ones among these closed discs are disjoint, since their boundary curves are. The complement of finitely many disjoint closed discs in the torus contains a curve of class $(1,0)$.
>
> In both cases a small isotopy in the complement of the $N_K$ makes the curve avoid the remaining vertices, which meet edges of colour $0$ only, and cross the edges transversally.
>
> **⟨2⟩2.** The trace $Z_p[x]$ may be read with the time cut along $\gamma$.
>
> **Proof.** Orient $\gamma$ so that its class is $(1,0)$. By Props. 1.10 and 1.11 an isotopy of the torus, starting at the identity, carries $\gamma$ to the standard space cycle. So it fixes the classes of both cycles. It carries the labelled diagram to an isotopic one, with the same trace by A52.1 ⟨1⟩1. That statement allows any number of strands at the new cut and edges that run back in time.
>
> **⟨2⟩QED.** Every edge met by $\gamma$ has colour $0$. As $P_0=P_0^2$ and $P_0$ is its own transpose under $R$, $P_0$ may be inserted at each crossing with $\gamma$, also where the edge runs back in time. So every strand at the cut is in $\mathcal V$, also if $w$ contains units. The operator at this cut on $\operatorname{Hom}(Fp,u^k)$ then contains the projection $P_0^{\otimes k}$, whose range is $\operatorname{Hom}(Fp,\mathcal V^k)=\operatorname{Hom}(Fp,1)\otimes V^{\otimes k}=0$. This includes $k=0$.

**⟨1⟩3 (sum over clusters).** Let $\mathcal W$ be the set of winding edge sets $K$, and $\rho(K)=r_1^{\lvert K\rvert}\max(1,r_0)^{6\lvert K\rvert}$. Then $W(n,m)\le J(n,m)\big(\exp(\sum_{K\in\mathcal W}\rho(K))-1\big)$.

> **⟨2⟩1.** For $p\in\mathfrak S$, $Z_p(n,m)=\sum_{\varnothing\ne\mathcal T\subset\mathcal W}(-1)^{\lvert\mathcal T\rvert+1}Z_p[c_{\mathcal T}]$. Here $c_{\mathcal T}$ is $1$ on $\bigcup\mathcal T$, is $0$ on every other edge that shares a vertex with this union, and is $*$ elsewhere. The sum runs over the sets $\mathcal T$ whose members pairwise share no edge and no vertex.
>
> **Proof.** Expand $1=P_0+P_1$ on every edge. By ⟨1⟩2 only the $x\in\{0,1\}^E$ with a winding cluster contribute. The indicator of this event is
> $$
> 1-\prod_{K\in\mathcal W}\big(1-\mathbf 1[K\text{ is a cluster of }x]\big)=\sum_{\varnothing\ne\mathcal T\subset\mathcal W}(-1)^{\lvert\mathcal T\rvert+1}\prod_{K\in\mathcal T}\mathbf 1[K\text{ is a cluster of }x].
> $$
> Two different clusters of one $x$ share no edge and no vertex, so other $\mathcal T$ give $0$. For the remaining $\mathcal T$ the product is $1$ exactly if $x=1$ on $\bigcup\mathcal T$ and $x=0$ on the other edges that share a vertex with it. Summing $Z_p[x]$ over the free edges restores $P_0+P_1=1$ there. This is linear in each insertion and uses no positivity of $Z_p[x]$.
>
> **⟨2⟩2.** $\sum_pd_p\lvert Z_p[c_{\mathcal T}]\rvert\le J(n,m)\prod_{K\in\mathcal T}\rho(K)$.
>
> **Proof.** Let $k_1=\sum_{K\in\mathcal T}\lvert K\rvert$ and $k_0$ be the numbers of edges of colour $1$ and $0$. Then $k_0\le6k_1$. By (3) the left side is at most $J[1]^{k_1/4nm}J[0]^{k_0/4nm}J^{1-(k_0+k_1)/4nm}=J\,r_1^{k_1}r_0^{k_0}$, and $r_0^{k_0}\le\max(1,r_0)^{6k_1}$.
>
> **⟨2⟩QED.** Multiply ⟨2⟩1 by $d_p$, sum over $\mathfrak S$ and use ⟨2⟩2. The sum over nonempty $\mathcal T$ of $\prod_{K\in\mathcal T}\rho(K)$ is at most $\prod_{K\in\mathcal W}(1+\rho(K))-1$.

**⟨1⟩4 (counting).** $\sum_{K\in\mathcal W}\rho(K)\le\Sigma$.

> **⟨2⟩1.** Each $K\in\mathcal W$ has at least $2m$ edges, one of them in the first time strip.
>
> **Proof.** An edge joins consecutive rows. A closed path of nonzero winding in time therefore uses an edge of each of the $2m$ time strips.
>
> **⟨2⟩2.** At most $(6e)^k$ connected sets of $k$ edges contain a given edge.
>
> **Proof.** Order the at most six neighbours of every edge. A spanning tree of the set, rooted at the given edge, embeds as a rooted subtree with $k$ nodes of the infinite tree in which every node has six ordered children, and the subtree determines the set. There are $\frac1{5k+1}\binom{6k}k\le\frac{(6k)^k}{k!}\le(6e)^k$ such subtrees.
>
> **⟨2⟩QED.** The first strip has $2n$ edges. So the sum is at most $2n\sum_{k\ge2m}\varrho(m)^k$.

**⟨1⟩QED.** ⟨1⟩3 and ⟨1⟩4.

**Output TW2.2 (criterion at one size).** *If $\varrho_n<1$, then $\lVert T_{p,n}\rVert\le\varrho_n^2\,\lambda_n$, that is $\ell_p(n)\ge2n\log(1/\varrho_n)$, for every $p\in\mathfrak S$ and so for every twisted $p$.*

**⟨1⟩1.** $\varrho(m)\to\varrho_n$ as $m\to\infty$ at fixed $n$.

**Proof.** $J[i]^{1/m}\to\lambda_n^{(i)}$ and $J^{1/m}\to\lambda_n>0$, since these are finite sums of $m$th powers with fixed positive weights.

**⟨1⟩QED.** For large $m$, $\varrho(m)<1$ and $\Sigma\le1$, so $\lVert T_{p,n}\rVert^m\le W(n,m)\le2\Sigma\,J(n,m)$ by (2) and $d_p\ge1$. Take $m$th roots. The factors $4n$ and $1/(1-\varrho(m))$ disappear.

## 3. Weak charged coupling

**Hypothesis (W).** $F=F_0+\eta G$ with $F_0,G\in\operatorname{End}(uu)$ both positive and fixed by $S$,
$$
 F_0=(P_0\otimes P_0)F_0(P_0\otimes P_0)\ge c_0\,P_0\otimes P_0,\quad c_0>0,\qquad \lVert G\rVert\le1,\qquad 0\le\eta\le\frac{c_0}{1000}.
$$
$\lVert\cdot\rVert$ is the operator norm. $G$ may have every block, including those with exactly one or three legs in $w$. Put
$$
 x=36e^2\,\frac\eta{c_0}\Big(1+\frac\eta{c_0}\Big)^6\le268\,\frac\eta{c_0}\le0.268,\qquad \beta=\max\{1,d_w/v\}.
$$

Such $F$ satisfy the standing assumption $T_n\ne0$, by TW2.3 ⟨1⟩2. The constant is $36e^2(1.001)^6=267.606\ldots$.

**Output TW2.3.** *Assume (W). For all even $n\ge4$ and all $p\in\mathfrak S$*
$$
 \lVert T_{p,n}\rVert\le x\,\lambda_n\le0.268\,\lambda_n,\qquad \ell_p(n)\ge1.3\,n .                                    \tag{4}
$$
*For even $n,m\ge4$ with $m\ge4\log\beta$ and $5n\beta x^m\le1$*
$$
 \sum_{p\in\mathfrak S}d_pZ_p(n,m)\le10\,n\,\beta\,x^m\,J(n,m).                                                        \tag{5}
$$

**⟨1⟩1.** If $0\le F'\le F''$ in $\operatorname{End}(uu)$, then the joint transfers satisfy $\lambda_n(F')\le\lambda_n(F'')$ and $J_{F'}(n,m)\le J_{F''}(n,m)$.

**Proof.** The translates of one coupon on disjoint pairs commute, so $0\le A'\le A''$ and $0\le B'\le B''$. $\operatorname{Tr}(A^{1/2}BA^{1/2})^m=\operatorname{Tr}(B^{1/2}AB^{1/2})^m$. For fixed $A$ the ordered eigenvalues of $A^{1/2}BA^{1/2}$ are nondecreasing in $B$, and for fixed $B$ those of $B^{1/2}AB^{1/2}$ are nondecreasing in $A$.

**⟨1⟩2.** $\lambda_n\ge c_0^{2n}$, $\lambda_n^{(1)}\le\eta^{2n}$, $\lambda_n^{(0)}\le(1+\eta/c_0)^{2n}\lambda_n$ and $J[0]\le(1+\eta/c_0)^{2nm}J$.

**Proof.** A step has $2n$ coupons. $F\ge F_0\ge c_0P_0\otimes P_0$, and the transfer of $P_0\otimes P_0$ is the projection $P_0^{\otimes2n}$, which is nonzero on $K_{1,n}$ since $V\ne0$. Next $F_{11}=\eta G_{11}\le\eta\,P_1\otimes P_1$. Finally $F_{00}=F_0+\eta G_{00}\le F_0+\eta P_0\otimes P_0\le(1+\eta/c_0)F_0\le(1+\eta/c_0)F$. Use ⟨1⟩1 and the degree $2n$ of a step, $2nm$ of the torus.

**⟨1⟩3.** The first line (4) holds.

**Proof.** By ⟨1⟩2 $\varrho_n\le6e(\eta/c_0)^{1/2}(1+\eta/c_0)^3=x^{1/2}<1$. Apply TW2.2. $-\log0.268>1.3$.

**⟨1⟩4.** For every object $X$ of $\mathcal C$, $\sum_pd_p\dim\operatorname{Hom}(Fp,X)=\mathcal Dd_X$.

**Proof.** Apply A52.1 to a single closed strand $X$ along the time cycle. In the original reading the operator is the identity of $\operatorname{Hom}(Fp,X)$. In the turned reading the time cut meets no strand, and $X$ becomes a side return along the new space cycle. This circle is essential in the torus. In the unit puncture the half-braiding is trivial, so by the slice formula A52.1 ⟨1⟩2 ⟨2⟩1 with $t=1_X$ the operator on $\operatorname{Hom}(1,1)$ is multiplication by the partial trace of $1_X$, which is $d_X$. Now use $\sum_pd_pf_p=\mathcal D\,g_1$.

**⟨1⟩5.** $J[1]\le(\eta/c_0)^{2nm}(d_w/v)^{2n}J$, and $\varrho(m)^{2m}\le\beta\,x^m$.

**Proof.** $F_{11}\le\eta P_1\otimes P_1$ and ⟨1⟩1, ⟨1⟩4 give $J[1]\le\eta^{2nm}\sum_pd_p\dim\operatorname{Hom}(Fp,w^{2n})=\eta^{2nm}\mathcal Dd_w^{2n}$. Likewise $J\ge c_0^{2nm}\mathcal Dv^{2n}$. So $r_1(m)\le(\eta/c_0)^{1/2}\beta^{1/2m}$ and $r_0(m)\le(1+\eta/c_0)^{1/2}$. Insert these in (1).

**⟨1⟩QED.** Let $m\ge4\log\beta$. Then $\varrho(m)\le x^{1/2}\beta^{1/2m}\le0.518\,e^{1/8}<0.6$. Hence $\Sigma\le5n\,\varrho(m)^{2m}\le5n\beta x^m\le1$ by ⟨1⟩5, and $e^\Sigma-1\le2\Sigma$. TW2.1 gives (5).

**Output TW2.4 (where dimensions enter).** *(i) The bound (4) has no dimension in it. In (5) dimension enters only through $\beta$. For $0<x<1$ the prefactor is a shift of the exponent, $\beta x^m=x^{m-m'}$ with $m'=\log\beta/\log(1/x)$. For $0<\delta\le1$ one has $W(n,m)\le\delta J(n,m)$ at every even*
$$
 m\ge\max\Big\{4,\ 4\log\beta,\ \frac{\log(10n/\delta)+\log\beta}{\log(1/x)}\Big\} .
$$
*For $x=0$, $W(n,m)=0$ at all even $n,m\ge4$.*

*(ii) Dimension restricts what (W) can contain. If $S(G)=G\ge0$ and $\lVert G\rVert\le1$, then with categorical traces*
$$
 \operatorname{Tr}G_{11}\le d_w,\qquad \frac{\operatorname{Tr}G_{11}}{d_w^2}\le\frac1{d_w},\qquad \operatorname{Tr}G_{11}^2\le d_w,\qquad c_0\le\frac{\lVert F_0\rVert}v .          \tag{6}
$$
*(iii) The third bound is attained. Let $w=a\bar a$ with the nested cup and $G=d_a^{-1}\,1_a\otimes R_aR_a^*\otimes1_{\bar a}$ on $ww=a\bar aa\bar a$, extended by $0$ to $uu$, where $R_a:1\to\bar aa$ is the standard cup. Then $G$ is a projection, $S(G)=G$ and $\operatorname{Tr}G^2=d_w$.*

**⟨1⟩1.** (i) holds.

**Proof.** Let $0<x<1$. The first identity is $x=e^{-\log(1/x)}$. The last lower bound on $m$ says $10n\beta x^m\le\delta$. Then $5n\beta x^m\le1$, and $m\ge4\log\beta$, so (5) applies. For $x=0$, (4) gives $T_{p,n}=0$ for $p\in\mathfrak S$.

**⟨1⟩2.** For $X\in\operatorname{End}(ww)$, $\operatorname{Tr}S(X)=R_w^*XR_w$, with $S$ the turn for $R_w$.

**Proof.** Close the two strands of $S(X)=(1\otimes R_w^*)(1\otimes X\otimes1)(R_w\otimes1)$ and straighten the zigzags. The left closed strand joins the two outer legs, and what remains is $X$ between one cup and one cap.

**⟨1⟩3.** (ii) holds.

**Proof.** The turn of a coupon with all four legs cut down to $w$ is the cut-down turn, because $R$ has no mixed part and $P_1$ is its own transpose. So $S(G_{11})=G_{11}$, and ⟨1⟩2 gives $\operatorname{Tr}G_{11}=R_w^*G_{11}R_w\le R_w^*R_w=d_w$. The third bound follows from $G_{11}^2\le G_{11}$. For the last, in the same way for $\mathcal V$, $c_0v^2\le\operatorname{Tr}F_0=R_{\mathcal V}^*F_0R_{\mathcal V}\le v\lVert F_0\rVert$.

**⟨1⟩4.** (iii) holds.

**Proof.** $R_a^*R_a=d_a$, so $G$ is a projection. $d_aG$ is the planar diagram on the four double legs in which each leg is joined to each of its two neighbours by one strand. This is invariant under the quarter turn, which moves the legs cyclically and straightens the strands. $\operatorname{Tr}G=d_a^{-1}d_a\,d_a\,d_a=d_a^2=d_w$, as the closure of $d_aG$ consists of three circles.

**⟨1⟩QED.** Steps 1, 3 and 4.

## 4. The closed traces in the same interval

**Output TW3.1.** *Assume (W). For even $n,m\ge\max\{4,4\log\beta\}$*
$$
 \lvert Z_1(n,m)-Z_1(m,n)\rvert\le\omega(n,m)\max\{Z_1(n,m),Z_1(m,n)\},\qquad \omega(n,m)=30\,\mathcal D\,\beta\,(n\,x^m+m\,x^n).     \tag{7}
$$

**⟨1⟩1.** One may assume $\omega(n,m)<1$. Then $5n\beta x^m\le1$ and $5m\beta x^n\le1$.

**Proof.** Both traces are positive, so (7) is trivial for $\omega\ge1$. Otherwise use $30\mathcal D\ge5$.

**⟨1⟩2.** $\lVert Z^{\rm tw}(n,m)\rVert\le10\,\mathcal D\,n\beta x^m\,Z_1(m,n)$, and the same with $n,m$ exchanged.

**Proof.** The Euclidean norm is at most the sum of the entries, and $d_p\ge1$. Every twisted $p$ is in $\mathfrak S$. So (5) bounds the norm by $10n\beta x^mJ(n,m)$, and $J(n,m)=\mathcal DZ_1(m,n)$.

**⟨1⟩QED.** Insert ⟨1⟩2 in TW1.1.

**Output TW3.2 (the joint test fails in the interval).** *Assume (W). Let $K=2^J$, $J\ge1$, and let $n\ge\max\{4,4\log\beta\}$ be even with $\omega(n,Kn)<1$. Then*
$$
 Q_n(Kn)\ge\mathcal D\,(1-\omega(n,Kn)),\qquad
 \pi_n(K)=\frac{Q_n(2Kn)}{Q_n(Kn)^2}\le\frac1{\mathcal D\,(1-\omega(n,Kn))}.                                             \tag{8}
$$
*Hence $\limsup_n\pi_n(K)\le1/\mathcal D\le\frac12$ and $\liminf_nQ_n(Kn)\ge\mathcal D\ge2$ for every fixed $K$. So no rule in (W) has $\liminf_n\pi_n(K)>\frac12$ along any doubling orbit, at any $K$. No heat bound is used.*

**⟨1⟩1.** The first bound of (8) holds.

**Proof.** $J(n,Kn)=\mathcal DZ_1(Kn,n)$. By (7) $Z_1(Kn,n)\ge(1-\omega)Z_1(n,Kn)$, also when $Z_1(Kn,n)$ is the larger. $Z_1(n,Kn)\ge\lambda_n^{Kn}$ by VR0(ii).

**⟨1⟩2.** $\pi_n(K)$ of [PR151](../vacuum-return/README.md#the-uniform-tests) is $Q_n(2Kn)/Q_n(Kn)^2$, and the second bound holds.

**Proof.** $\pi_n(K)=\dfrac{Z_1(2Kn,n)}{\mathcal DZ_1(Kn,n)^2}=\dfrac{J(n,2Kn)}{J(n,Kn)^2}$ by VR0(i). $Q_n$ is nonincreasing, so this is at most $1/Q_n(Kn)$.

**⟨1⟩QED.** $\omega(n,Kn)=30\mathcal D\beta(nx^{Kn}+Knx^n)\to0$ as $n\to\infty$, since $x<1$ and $\beta,K$ are fixed.

**Scope.** The interval is $0\le\eta\le c_0/1000$ relative to a background with $F_0\ge c_0P_0\otimes P_0$, and the perturbation $\eta G$ is itself positive and self-turned. This is not a norm neighbourhood of $F_0$ among all self-turned rules. TW2 and TW3 say nothing about a rule outside (W), for which $\varrho_n<1$ is a sufficient condition for confinement and is not claimed to be necessary. They do not say where a light charge could first appear, or that it does.
