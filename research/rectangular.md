# Rectangular banded isometries and their unitary completion

*14 December 2026. Argument of W9 by GPT-6.3 Astra, written up and refereed by Opus 5.5. Proposition W9′, the spread $3R-1$ and the sharpness example were added by the referee and re-derived in an [audit by Sonnet 5.5](reviews/rectangular.md#audit-by-sonnet-55). The audit repaired the indexing in Lemma W9.1.*

**Question.** Let a coarse chain of $N$ sites sit inside a fine chain of $M$ sites by a banded isometry $S$, with any ratio, any mesh and no translation invariance. Is $S$ the low-pass part of a banded unitary bank on the finite fine chain, and does that bank factor into two layers of local blocks, as Lemma A of [lift.md](lift.md) does on $\mathbb Z$?

**Answer in brief.** Yes, after moving each coarse slot by at most $r$. Gram–Schmidt on the columns of $Q=1-SS^*$, in site order, gives details of support $[p,p+2r]$, and the non-pivot sites sit within $r$ of the anchors by a rank count. The completion has bandwidth at most $2r$ and splits into two layers of blocks of width at most $4r$ on the finite line. Pinning the slots at the anchors can force bandwidth $M-1$.

## 1. Setting

Put $[M]=\{1,\dots,M\}$, $P_i=\mathrm{span}\{e_1,\dots,e_i\}$ with $P_0=0$, and $1\le N\le M$. Let $S\colon\mathbb C^N\to\mathbb C^M$ be an isometry, $S^*S=1_N$, with columns $s_j=Se_j$. *Anchors* are integers $a_1<\dots<a_N$ in $[M]$, and $S$ has *radius* $r\ge0$ about them if
$$S_{ij}=0\quad\text{whenever }|i-a_j|>r.$$
Nothing is assumed about densities, spacings $a_{j+1}-a_j$, the ratio $M/N$ or stationarity. Write $A(t)=\#\{j:a_j\le t\}$, $Q=1-SS^*$ and $D_i=P_i\cap\mathrm{ran}\,S$. A matrix $U$ on $\mathbb C^M$ has *bandwidth* $\le R$ if $U_{ik}=0$ for $|i-k|>R$.

**Anchors always exist.** Since $N\le M$, the choice $a_j=j$ is allowed, as is the balanced choice $a_j=\lceil jM/N\rceil$, and every $S$ has radius $M-1$ about any anchors. The theorem has content only when $r$ is small compared with $M$.

## 2. Results

**Theorem W9 (completion after moving slots).** Let $S$ have radius $r$ about strictly increasing anchors $a_j$. Run Gram–Schmidt on $Qe_1,Qe_2,\dots,Qe_M$ in this order, discarding each vector that depends on the earlier ones. Call $i$ a *pivot* if $Qe_i$ is kept, let $w_i$ be the normalised new direction at pivot $i$, and let $b_1<\dots<b_N$ be the non-pivots. Then

1. there are exactly $M-N$ pivots and $\mathrm{supp}\,w_p\subset[p,\min(M,p+2r)]$,
2. the number of non-pivots in $[1,i]$ equals $\dim D_i$, and $A(i-r)\le\dim D_i\le A(i+r)$,
3. $|b_j-a_j|\le r$ for every $j$,
4. $Ue_{b_j}=s_j$ and $Ue_p=w_p$ define a unitary $U$ of bandwidth $\le2r$ with $U\iota_b=S$, where $\iota_b e_j=e_{b_j}$ is the order-preserving slot isometry.

*Proof.* (1) $Q$ is the projection onto $(\mathrm{ran}\,S)^\perp$, of rank $M-N$, and $Q_{ik}=\delta_{ik}-\sum_jS_{ij}\bar S_{kj}$ vanishes unless $|i-k|\le2r$, since both $i$ and $k$ must lie within $r$ of one $a_j$. The kept vectors span $QP_M=\mathrm{ran}\,Q$, so there are $M-N$ pivots. At pivot $p$ the vector $w_p$ lies in $\mathrm{ran}\,Q$ and is orthogonal to $QP_{p-1}$. So $\langle e_k,w_p\rangle=\langle Qe_k,w_p\rangle=0$ for $k<p$. Also $w_p\in QP_p$, and each $Qe_k$ with $k\le p$ is supported in $[1,k+2r]$.

(2) The number of pivots in $[1,i]$ is $\dim QP_i$. By rank–nullity for $Q|_{P_i}$ the non-pivots number $\dim\ker Q|_{P_i}=\dim(P_i\cap\mathrm{ran}\,S)$. For the lower bound, every $s_j$ with $a_j\le i-r$ lies in $P_i$, and these columns are orthonormal. For the upper bound, $v\in D_i$ satisfies $v=SS^*v$, so $v\mapsto S^*v$ is injective on $D_i$, and $(S^*v)_j=\sum_{k\le i}\bar S_{kj}v_k$ vanishes unless $a_j-r\le i$.

(3) By definition exactly $j-1$ non-pivots lie in $[1,b_j-1]$ and $j$ lie in $[1,b_j]$. If $b_j\ge a_j+r+1$ then $a_1,\dots,a_j\le b_j-1-r$, and (2) at $i=b_j-1$ gives $j-1\ge A(b_j-1-r)\ge j$. If $b_j\le a_j-r-1$ then only $a_1,\dots,a_{j-1}$ can be at most $b_j+r$, and (2) at $i=b_j$ gives $j\le A(b_j+r)\le j-1$. Both are absurd.

(4) The $s_j$ are orthonormal and span $\mathrm{ran}\,S$, the $w_p$ are orthonormal and span $\mathrm{ran}\,Q$, and the two spaces are orthogonal. So $U$ maps an orthonormal basis to one. Column $b_j$ has entries only in rows $i$ with $|i-a_j|\le r$, so $|i-b_j|\le2r$ by (3). Column $p$ has entries only in $[p,p+2r]$ by (1). $\square$

**Degenerate cases.** If $r=0$ then $s_j=\lambda_je_{a_j}$ with $|\lambda_j|=1$, $Q$ is the coordinate projection off the anchors, $b=a$ and $U$ is diagonal. If $M=N$ then $a_j=j$, $Q=0$, there are no pivots, $b_j=j$ and $U=S$, of bandwidth $\le r$.

**Pinning can fail.** Take $M=N+1$, $a_j=j$ and $s_j=e_{j+1}$, so $r=1$. A unitary with $Ue_{a_j}=s_j$ for all $j$ must send $e_M$ to a multiple of $e_1$, so its bandwidth is $M-1$. The only free slot is site $M$, while $\mathrm{ran}\,Q=\mathbb Ce_1$ sits at site $1$. Theorem W9 instead finds the pivot $1$, $b_j=j+1$ and $U=1$.

**Sharpness for $r=1$.** Take $M=3$, $N=1$, $a_1=2$ and $s_1=(1,1,1)/\sqrt3$. Any unitary with $Ue_b=s_1$ for some $b$ has bandwidth $\ge2$. For $b=1$ or $b=3$ this is read off column $b$. For $b=2$, bandwidth $1$ would force columns $1$ and $3$ to be multiples of $(1,-1,0)$ and $(0,1,-1)$, which are not orthogonal. Whether $2r$ is optimal for $r\ge2$ is not settled.

**Lemma W9.1 (two layers on the finite line).** Let $U$ be unitary on $\mathbb C^M$ with bandwidth $\le R$, $R\ge1$. Put $k_m=2Rm$ for $m=1,\dots,L$, where $L\ge0$ is the largest $m$ with $k_m<M$, and $k_0=0$, $k_{L+1}=M$. Put $W_m=[k_m-R+1,\min(M,k_m+R)]$ for $1\le m\le L$. There are unitaries $B_m$ on $\ell^2(W_m)$, $1\le m\le L$, and $C_m$ on $\ell^2((k_{m-1},k_m])$, $1\le m\le L+1$, with
$$U=\Big(\bigoplus_mB_m\Big)^*\Big(\bigoplus_mC_m\Big),$$
each sum acting as the identity off its intervals. All blocks have width at most $2R$, the last window and the last $C$ block may be shorter, and no site is added or wrapped.

*Proof.* Columns of $U$ up to $k$ have entries only in rows up to $k+R$, and the same holds for $U^*$. So $P_{k-R}\subset UP_k\subset P_{k+R}$, with indices clipped to $[0,M]$. Fix $k=k_m$ with $1\le m\le L$. Then $k-R\ge R\ge1$, and $UP_k=P_{k-R}\oplus\mathcal M$ with $\mathcal M\subset\ell^2(W_m)$ and $\dim\mathcal M=R$. The space $\mathcal N=\mathrm{span}\{e_{k-R+1},\dots,e_k\}$ also has dimension $R$ inside $\ell^2(W_m)$. Choose $B_m$ with $B_m\mathcal M=\mathcal N$. The windows are disjoint, and for $m'\ne m$ the window $W_{m'}$ lies in $[1,k-R]$ or in $[k+R+1,M]$. So $B=\bigoplus B_m$ fixes $P_{k-R}$ and maps $UP_k$ onto $P_k$. Hence $C=BU$ preserves every $P_{k_m}$ and is block diagonal on the intervals $(k_{m-1},k_m]$. If $L=0$ then $B=1$ and $C=U$. $\square$

On a finite chain every unitary has index zero, so the shift $S^\nu$ of Lemma A does not occur.

**Corollary W9.2 (bank on the fine chain).** If $r\ge1$ and $R=2r$, the completion of W9 is $U=B^*C$ with blocks of width at most $4r$, and $U\iota_b=S$. For $r=0$ it is diagonal.

**Proposition W9.3 (spread of the many-body lift).** Let $\mathcal A_I=\mathrm{End}_{\mathcal C}(X^I)$ for $I\subset[M]$, with $X$ as in [lift.md](lift.md) or a generating site $Y=1\oplus B$ as in [generator.md](generator.md). Let $T_U$ be the block lift of Lemma B of lift.md applied to $u=U$ on $D=[M]$. If $U$ has bandwidth $\le R$, then
$$T_U\,\mathcal A_I\,T_U^*\subset\mathcal A_{I^{+(3R-1)}\cap[M]},$$
and the same holds for $T_U^*$. For $U$ from W9 this is $6r-1$.

*Proof.* By Lemma B, $T_U=T_{B^*}T_C$ with $T_C=\bigotimes_mT_{C_m}$ and $T_{B^*}=\bigotimes_mT_{B_m^*}$, identity elsewhere. Let $I=[x,y]$. Blocks of $T_C$ disjoint from the hull of $I$ and the blocks meeting it commute with $\mathcal A_I$ by interchange. So $T_C\mathcal A_IT_C^*\subset\mathcal A_{[x',y']}$, where $x'=k_{m-1}+1\ge x-2R+1$ and $y'=k_{m'}\le y+2R-1$ are block ends. A window meeting $[x',y']$ is contained in $[x'-R,y'+R]$, because the windows straddle the cuts symmetrically. The same argument with the roles of the layers exchanged treats $T_U^*=T_C^*T_B$. $\square$

The general bound of W7 (a) would give $4R-2$. The gain comes from the half-period offset of the two layers.

**Proposition W9′ (ordered intervals).** Let $S$ be an isometry whose columns satisfy $\mathrm{supp}\,s_j\subset[l_j,h_j]$, with $l_1\le\dots\le l_N$ and $h_1\le\dots\le h_N$. Run the same Gram–Schmidt. Then $b_j\in[l_j,h_j]$, and $\mathrm{supp}\,w_p\subset[p,\max(p,h_{J(p)})]$ with $J(p)=\max\{j:l_j\le p\}$, read as $[p,p]$ if no such $j$ exists. So $U$ has bandwidth at most $\max_j(h_j-l_j)$.

*Proof.* The rank count of W9 (2) gives $\#\{j:h_j\le i\}\le\dim D_i\le\#\{j:l_j\le i\}$. If $b_j>h_j$ then $h_1,\dots,h_j\le b_j-1$, and if $b_j<l_j$ then $l_j,\dots,l_N>b_j$. Each contradicts the count as in (3). Each $Qe_k$ is supported in $\{k\}$ together with the windows containing $k$, hence in $[1,\max(k,h_{J(k)})]$, and both $J$ and $h$ are monotone. The bandwidth bound uses $l_{J(p)}\le p$. $\square$

Nondecreasing anchors with ties, and even real anchors, give ordered windows. So strictness of the $a_j$ is never used. Unordered windows can be enlarged to the ordered hulls $l'_j=\min_{k\ge j}l_k$ and $h'_j=\max_{k\le j}h_k$ at the cost of width. Some order is needed for this proof. With $M=3$, windows $[1,3]$ and $[2,2]$ and $s_1=e_3$, $s_2=e_2$, the Gram–Schmidt gives $b=(2,3)$ and $b_2\notin[2,2]$.

## 3. Choosing the details

**Projection–Gram algorithm.** Given desired detail stencils $d_1,\dots,d_L$ in site order, proceed as follows.

1. form $q_k=Qd_k=d_k-S(S^*d_k)$,
2. form the Gram matrix $G_{kl}=\langle d_k,Qd_l\rangle$,
3. take its pivoted Cholesky factor $G=R^*R$ in the given order, discarding dependent rows,
4. set $w=qR^{-1}$ on the kept indices, giving $M-N$ orthonormal details if the $q_k$ span $\mathrm{ran}\,Q$.

W9 is the case $d_k=e_k$.

**Cautions on locality.**

- Projection widens each stencil by up to $2r$ on each side.
- The output depends only on the flag $\mathrm{span}\{q_1,\dots,q_p\}$. It is compactly supported on the left if the earlier span contains $QP_t$ for some $t$ close to $p$, and then $w_p$ vanishes on $[1,t]$. A causal stencil family, with $\mathrm{span}\{d_1,\dots,d_t\}=P_t$, reproduces W9 up to phases.
- Centred stencils such as Haar differences generally give orthonormal details with tails reaching the left end of the chain. Löwdin orthogonalisation $G^{-1/2}$ is not compactly supported in general. Exponential decay under a spectral gap of $G$ is an expectation and is not shown.
- Reversing the order gives the mirror theorem, with details supported in $[p-2r,p]$.
- In floating point the pivot test is a rank decision with a tolerance, and near-dependent stencils make $R^{-1}$ large.

## 4. Open claims and scope

- **Anyon lift of $S$.** Inserting vacancies on the detail sites and moving the coarse word onto the slots $b_j$, with a central vacancy and a shuffle in the manner of Lemma C, is the content of W10 in [anyon-bank.md](anyon-bank.md). Proposition W9.3 concerns the square $U$ only.
- **Mesh and continuum.** The anchors may encode any physical mesh, for instance $a_j=\lceil jM/N\rceil$. Moving a slot by $r$ fine sites is a relabelling that one hopes is negligible as the fine spacing vanishes. Nothing here concerns towers, density of ranges, approximation, smoothness or vanishing moments of the details.
- **Optimality.** The bandwidth $2r$ is attained for $r=1$. For $r\ge2$ the optimal bandwidth is open. The uniform vector on $2r+1$ sites is not claimed to be sharp for $r\ge2$.
- **Choice.** The completion depends on the Gram–Schmidt order and on phases. No canonical choice is claimed.

## 5. Diagnostics

None in the repository. The statements were checked by hand, including the pinned example and the three-site example.

## References

- Lemma A, Lemma B and Theorem W7 (a) of [lift.md](lift.md), with the extension to generating sites in K11 of [generator.md](generator.md). Lemma W9.1 is the finite-line analogue of Lemma A (2) with index zero.
- No external source is used. No priority is claimed.
