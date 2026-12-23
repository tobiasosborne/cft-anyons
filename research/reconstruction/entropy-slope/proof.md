# What does the finite-size excess of a turned transfer count in space?

*23 December 2026. PR176, outputs ES0–ES5, by Claude Opus 5.6. Revised after the [review by gpt-6.2-sol](../../reviews/reconstruction/entropy-slope/review-sol.md): ES1 ⟨1⟩1–3, ES4 ⟨1⟩4 and ES5 ⟨1⟩4 follow its additions A, D and B. ES1 ⟨1⟩1 ⟨2⟩2 follows the endpoint cut of the [recheck](../../reviews/reconstruction/entropy-slope/recheck-sol.md). [Guide, scope and limitations](README.md)*

**Question.** Let $\kappa_n=n(\Lambda_n-fn)$ be the scaled finite-size excess of a positive local transfer that equals its own quarter turn. Which property of a state on actual arcs does it measure?

**Answer.** $\kappa_n/n$ bounds from below the entropy per cell of the state of an **infinite cylinder** of circumference $n$ on segments **along its axis**. For a strictly positive face, and $n/2$ also a size, the limiting entropy per cell is at most $4\kappa_{n/2}/n$. For arcs **round** the cylinder no such estimate is given.

**Mechanism.** Cut the cylinder along a segment of the axis and glue $\alpha$ copies crosswise. Along the segment the $\alpha$ circles become one circle of circumference $\alpha n$. So the $\alpha$th power of the density has a trace governed by $\lambda_{\alpha n}/\lambda_n^\alpha$.

## 1. Inputs, states and entropy

**Category.** $\mathcal C$ is a unitary fusion category with $\mathcal D=\sum_{x\in\operatorname{Irr}\mathcal C}d_x^2>1$. The label $p$ runs over the simple objects of $Z(\mathcal C)$, $d_p\ge1$, and $\mathsf F$ is the forgetful functor. Put $r=\lvert\operatorname{Irr}\mathcal C\rvert$ and $d_*=\max_{x\in\operatorname{Irr}\mathcal C}d_x$. No braiding, fibre functor, integrality or multiplicity-freeness is assumed.

**Rule.** As in [VR0(iv)](../vacuum-return/closed.md#1-families-of-transfers) of PR151. $u$ is symmetrically self-dual, $Y=uu$ generates $\mathcal C$ and contains $1$. $F\in\operatorname{End}(uu)$ satisfies $F\ge0$ and $S(F)=F$ for the quarter turn $S$. A *cell* is a pair $uu$. On $K_{p,m}=\operatorname{Hom}(\mathsf Fp,u^{2m})$ let $\mathsf A$ and $\mathsf B$ be the products of the translates of $F$ over the pairs inside the $m$ cells and over the $m$ pairs across neighbouring cells, cyclically. Put $T_{p,m}=\mathsf A^{1/2}\mathsf B\mathsf A^{1/2}$ and $T_m=\bigoplus_pT_{p,m}$. A *size* is an even integer $\ge4$.

**(F)** denotes the hypotheses $F\ge0$, $S(F)=F$ and $T_m\ne0$ for every size $m$. (F) is assumed throughout. ES4(ii) and (iii) use only $\mathcal C$, $u$ and $Y$.

**(S)** denotes the additional hypothesis $F\ge c$ for some $c>0$. Then put $k=\max(\lvert\log c\rvert,\lvert\log\lVert F\rVert\rvert)$. Under (S) all $T_m$ are invertible and nonzero. (S) is assumed only where stated.

**Numbers.** $\lambda_m=\lVert T_m\rVert$, $\Lambda_m=\log\lambda_m$, $J(m,t)=\sum_pd_p\operatorname{Tr}T_{p,m}^t$, $Z_1(m,t)=\operatorname{Tr}T_{1,m}^t$. For a size $m$ let $f=\lim_m\Lambda_m/m$, $a_m=\Lambda_m-fm$, $\kappa_m=ma_m$ and $\gamma_m=m(2\Lambda_m-\Lambda_{2m})$. All logarithms are natural.

**Entropy.** For an object $X$ let $\operatorname{Tr}_X$ be the categorical trace on $\operatorname{End}(X)$. On the block of $x\in\operatorname{Irr}\mathcal C$, a full matrix algebra on $\operatorname{Hom}(x,X)$, it is $d_x$ times the ordinary trace $\operatorname{tr}$. On $\operatorname{End}X\otimes\operatorname{End}X'$ use the product trace. The inclusion of this algebra in $\operatorname{End}(XX')$ preserves traces. A state $\varphi$ has a density $\rho\ge0$, $\varphi(Q)=\operatorname{Tr}(\rho Q)$, with respect to a chosen faithful trace, and the entropy $S(\varphi)=-\operatorname{Tr}\rho\log\rho$. Every minimal projection has categorical trace at least $1$, so $\rho\le1$ and $S\ge0$. If $\varphi$ gives the block $x$ the probability $p_x$, then
$$S(\varphi)=S^{\rm ord}(\varphi)+\sum_xp_x\log d_x ,\tag{1}$$
where $S^{\rm ord}$ is the entropy for the ordinary trace. The relative entropy $D(\varphi\Vert\psi)=\operatorname{Tr}\rho(\log\rho-\log\sigma)$ does not depend on the trace, also for unnormalised $\psi$. For commuting arcs $A,B$ the *mutual information* $I(A{:}B)$ is the relative entropy, on $\operatorname{End}A\otimes\operatorname{End}B$, of the joint state to the product of its marginals. So $I(A{:}B)=S(A)+S(B)-S(A\otimes B)$, where $S(A\otimes B)$ is the entropy on $\operatorname{End}A\otimes\operatorname{End}B$. This is in general not the entropy on $\operatorname{End}(AB)$ for neighbouring arcs.

**Singular densities.** The algebras are finite-dimensional, so entropies are continuous in the state, and so are relative entropies that are written as differences of entropies. Where a logarithm of a density, of a marginal or of a conditional expectation $E(\rho)$ occurs, first replace $\varphi$ by $(1-\epsilon)\varphi+\epsilon\chi$ with a faithful state $\chi$. Its marginals and conditional expectations are faithful. Then let $\epsilon\to0$. This covers kernels and blocks of probability zero.

**Two states of circumference $n$.** Here $n$ is a size. A word on whole cells is inserted between the two factors $\mathsf A^{1/2}$ of neighbouring steps.

- **Ring state** $\omega_n$. Time runs along the axis and the arcs lie on the circle of $n$ cells. $\omega_n(Q)=\operatorname{Tr}(P_nQ)/N_n$ for $Q\in\operatorname{End}(u^{2\ell})$, $1\le\ell\le n-1$, where $P_n$ projects $K_{1,n}$ on the full eigenspace of $T_{1,n}$ at $\lambda_n$ and $N_n=\operatorname{rank}P_n$. Its entropy is $S_n(\ell)$.
- **Line state** $\bar\omega_n$. Time runs round the circle and the segments lie on the infinite axis. For $Q\in\operatorname{End}(u^{2\ell})$, $\ell\ge1$,
$$\bar\omega_n(Q)=\lim_{L\to\infty}\tau_{L,n}(Q),\qquad\tau_{L,n}(Q)=J(L,n)^{-1}\sum_pd_p\operatorname{Tr}_{K_{p,L}}(T_{p,L}^{\,n}Q)\quad(L\text{ a size}).$$
Its density for $\operatorname{Tr}_{u^{2\ell}}$ is $\bar\rho_{n,\ell}$ and its entropy $\bar S_n(\ell)$. The limit is taken at **fixed** $n$ and $\ell$. It exists by ES1.

Put $S_n(0)=\bar S_n(0)=0$. Both states are invariant under shifts by one cell, since rotations by whole cells commute with $T_m$ and move words, by A1 and A2 of [the lattice annulus](../../annulus-lattice.md#2-results).

| Input | Statement used |
|---|---|
| [VR0(iv)](../vacuum-return/closed.md#1-families-of-transfers) and its proof ⟨1⟩4 | $\sum_pd_p\operatorname{Tr}T_{p,m}^t$ is the closed checkerboard with faces at $(i,j)$, $i+j$ even, on periods $(2m,2t)$, and the turn exchanges the periods |
| [VR0(i), (ii)](../vacuum-return/closed.md#1-families-of-transfers) | $J(m,t)=\mathcal DZ_1(t,m)$ for sizes $m,t$. $\lambda_m$ is an eigenvalue of $T_{1,m}$ |
| [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace) with ⟨1⟩1, and $C_{1p}=d_p/\mathcal D$ from [PR151 §1](../vacuum-return/closed.md#1-families-of-transfers) (1) | For a torus diagram $\mathsf D$ with arbitrary coupons, $\sum_pd_pf_p(\mathsf D)=\mathcal D\,g_1(\mathsf D)$, where $f$ and $g$ are the puncture traces in the two readings. Isotopy invariance |
| [PR160 Output B(i), (ii)](../intermediate-sizes/progression.md#1-inputs-and-a-convex-bulk-term) with $b=j_0=2$ | $\lambda_m=\lVert T_{1,m}\rVert$. $f$ is finite. On the sizes $a_m\ge0$, $a_m$ is nonincreasing and convex |
| Ruskai, [arXiv:quant-ph/0205064v2](https://arxiv.org/pdf/quant-ph/0205064v2) | (K) Klein's inequality $\operatorname{tr}A(\log A-\log B)\ge\operatorname{tr}(A-B)$, Theorem 3, [p. 8](https://arxiv.org/pdf/quant-ph/0205064v2#page=8). (M) Relative entropy does not increase under trace-preserving completely positive maps, (7), and also for an unnormalised second argument, since normalising it adds the same constant on both sides, [p. 4](https://arxiv.org/pdf/quant-ph/0205064v2#page=4). (T) $\lvert S^{\rm ord}(1)-S^{\rm ord}(2)\rvert\le S^{\rm ord}(12)\le S^{\rm ord}(1)+S^{\rm ord}(2)$, §3.3, [p. 9](https://arxiv.org/pdf/quant-ph/0205064v2#page=9). All in finite dimension |

(K) holds for any faithful trace on a finite sum of matrix blocks, since it can be applied in each block with a positive weight. It extends to $A\ge0$ by continuity. Restriction of states to a unital subalgebra is a map as in (M) for the ordinary densities.

**Consequences of $a_m$.** For a size $n$ and an integer $\alpha\ge2$ put $\gamma_n^{(\alpha)}=\frac n{\alpha-1}(\alpha\Lambda_n-\Lambda_{\alpha n})=\frac n{\alpha-1}(\alpha a_n-a_{\alpha n})$. So $\gamma_n^{(2)}=\gamma_n$. Then
$$\kappa_n\le\gamma_n^{(\alpha)}\le\gamma_n\le2\kappa_n .\tag{2}$$

**⟨1⟩1.** $\kappa_n\le\gamma_n^{(\alpha)}$.

**Proof.** $a_{\alpha n}\le a_n$ by PR160 B(ii), so $\alpha a_n-a_{\alpha n}\ge(\alpha-1)a_n$.

**⟨1⟩2.** $\gamma_n^{(\alpha)}\le\gamma_n$.

**Proof.** Convexity of $a$ on the sizes at $n<2n\le\alpha n$ reads $(\alpha-1)a_{2n}\le(\alpha-2)a_n+a_{\alpha n}$. So $\alpha a_n-a_{\alpha n}\le(\alpha-1)(2a_n-a_{2n})$.

**⟨1⟩3.** $\gamma_n\le2\kappa_n$.

**Proof.** $\gamma_n=n(2a_n-a_{2n})$ and $a_{2n}\ge0$.

**⟨1⟩4. QED.** Steps ⟨1⟩1–3 are the three inequalities of (2).

## 2. ES0. Three finite-dimensional facts

**Output ES0.** *(i) For $Q\in\operatorname{End}(u^{2m})$, $m$ a size, $\sum_pd_p\operatorname{Tr}_{K_{p,m}}(Q)=\mathcal D\operatorname{Tr}_{u^{2m}}(Q)$.*

*(ii) $\ell\mapsto\bar S_n(\ell)$ is concave on $\ell\ge0$ and $\ell\mapsto S_n(\ell)$ is concave on $0\le\ell\le n-1$.*

*(iii) If $\mathfrak M\subset\mathfrak B$ are finite-dimensional with a faithful trace on $\mathfrak B$ restricted to $\mathfrak M$, the entropy of a state on $\mathfrak B$ is at most that of its restriction to $\mathfrak M$.*

**⟨1⟩1.** (i) holds.

**Proof.** Place the coupon $Q$ on the torus with its $2m$ strands closed in the time direction. Its trace in the puncture $p$ is $\operatorname{Tr}_{K_{p,m}}(Q)$. By A52.1 the left side is $\mathcal Dg_1$. Choose the cut of the turned reading between the last strand and the first one. It meets no strand, so its space is $\operatorname{Hom}(1,1)=\mathbb C$. The diagram is then the planar closure of $Q$, with value $\operatorname{Tr}_{u^{2m}}(Q)$.

**⟨1⟩2.** For objects $X_1,X_2,X_3$ and a state on $\operatorname{End}(X_1X_2X_3)$, $S(123)+S(2)\le S(12)+S(23)$.

**Proof.** By continuity let the state be faithful. Let $\rho_{123}$ be the density and $\rho_{12},\rho_{23},\rho_2$ those of the restrictions. They are categorical partial traces. Then $D(\rho_{123}\Vert\rho_{12}\otimes1)=S(12)-S(123)$. Restrict both functionals to $1\otimes\operatorname{End}(X_2X_3)$. The first gives $\rho_{23}$. The second gives $\rho_2\otimes1$, because the partial traces over $X_1$ and over $X_3$ commute. The relative entropy of the restrictions is $S(2)-S(23)$. Use (M).

**⟨1⟩3.** (ii) holds.

**Proof.** Take one cell for $X_1$, $\ell-1\ge0$ cells for $X_2$ and one cell for $X_3$ in ⟨1⟩2. By shift invariance $S(\ell+1)+S(\ell-1)\le2S(\ell)$. For $\ell=1$, $X_2=1$ and $S(2)=0$ there. On the ring the arc has $\ell+1\le n-1$ cells.

**⟨1⟩4.** (iii) holds.

**Proof.** By continuity let the state be faithful. Let $E$ be the trace-preserving conditional expectation on $\mathfrak M$. The density of the restriction is $E(\rho)$, and $S(E(\rho))-S(\rho)=D(\rho\Vert E(\rho))\ge0$ by (K).

**⟨1⟩5. QED.** Steps ⟨1⟩1, ⟨1⟩3 and ⟨1⟩4.

## 3. ES1. The slope of the line entropy

**Output ES1.** *Let $n$ be a size. The limit $\bar\omega_n$ exists. For all integers $\ell\ge1$, $h\ge0$ and $\alpha\ge2$:*

*(i) $\displaystyle-\frac1{\alpha-1}\log\operatorname{Tr}\bar\rho_{n,\ell}^{\,\alpha}\ge\frac\ell n\gamma_n^{(\alpha)}\ge\frac\ell n\kappa_n$, and $-\log\lVert\bar\rho_{n,\ell}\rVert\ge\frac\ell n\kappa_n$.*

*(ii) $\displaystyle\bar S_n(\ell+h)-\bar S_n(\ell)\ge\frac hn\gamma_n\ge\frac hn\kappa_n$.*

*Neither (S) nor a heat bound nor a simple ground is assumed.*

**⟨1⟩1. Geometry.** Let $L>\ell$ be a size. Let the faces of $\sum_pd_p\operatorname{Tr}T_{p,L}^n$ sit at $(i,j)$, $i+j$ even, with the column $i$ modulo $2L$ and the row $j$ modulo $2n$. Every edge joins some $(i,j)$ to $(i\pm1,j+1)$. Rows with $j$ even carry $\mathsf A$, on the cells numbered by the even $i$. A segment of $\ell$ cells is a slit in row $0$ from $(-1,0)$ to $(2\ell-1,0)$, through the faces in the columns $i=0,2,\dots,2\ell-2$. In the turned reading the angular coordinate is $s=j$, modulo $2n$, the word starts at $s=0$, and time runs along the columns. The $n$ *turned cells* are the pairs of strands at the faces of odd columns, centred at $s=1,3,\dots,2n-1$. Then:

*(a) The slit splits only faces of even columns, in the original reading, into $F^{1/2}F^{1/2}$. The turned cuts run along odd columns and split only faces there, in the turned reading, into $S(F)^{1/2}S(F)^{1/2}$. At the ends $(-1,0)$ and $(2\ell-1,0)$ of the slit there is no face and no edge.*

*(b) With $Q$ in the slit, both trace cuts of A52.1 can be chosen to miss all coupons.*

*(c) In the unit puncture, the turned step from one odd column to the next odd column is $T_{1,n}$, if no $Q$ lies between them.*

> **⟨2⟩1.** (a) holds.
>
> **Proof.** The faces in row $0$ have even $i$, and those in an odd column have odd $j$. So no face is split twice. The ends of the slit have $i+j$ odd, so they are not faces, and the edges next to them pass through $(\pm\frac12,\pm\frac12)$ relative to them. No relation between $S(F^{1/2})$ and $F^{1/2}$ is used.
>
> **⟨2⟩2.** (b) holds.
>
> **Proof.** Take the original trace cut at a half-integer height away from row $0$. It crosses edges only. Take the turned trace cut along the column $-1$, between the two halves of each of its faces. This column exists for every $L>\ell$, also for $L=\ell+1$. The slit has $2\ell$ ends on each side, two at each of the split faces in the columns $0,2,\dots,2\ell-2$. So $Q$ and all these ends can be placed in the open strip $-1<i<2\ell-1$. By ⟨2⟩1 the cut passes $(-1,0)$ off all faces and edges, so it misses $Q$. The two cuts cross at a point $(-1,j)$ with $j$ half-integer, which lies on no edge and no coupon.
>
> **⟨2⟩3.** (c) holds.
>
> **Proof.** By $S(F)=F$ every face is $F$ in the turned reading. The halves on the two odd columns give the outer factors $\mathsf A^{1/2}$ on the $n$ turned cells. The even column between them has its faces at $s=0,2,\dots,2n-2$. They act on the pairs across neighbouring turned cells, and the one at $s=0$ acts across the angular seam. So they give $\mathsf B$, where the face at the seam is read with the recut of [A1](../../annulus-lattice.md#2-results). In the unit puncture the half-braiding in this recut is trivial, and only the bend of the word remains.
>
> **⟨2⟩4. QED.** Steps ⟨2⟩1–3.

**⟨1⟩2.** Let $\Omega_1,\dots,\Omega_N$ be an orthonormal basis of the eigenspace of $T_{1,n}$ at $\lambda_n$, $N=N_n$. For $Q\in\operatorname{End}(u^{2\ell})$ let $V_Q$ on $K_{1,n}$ be the turned strip between the cuts along the columns $-1$ and $2\ell-1$, with the inner halves of the faces on these columns and with $Q$ in the slit. Then the limit exists and
$$\bar\omega_n(Q)=\frac1{N\lambda_n^\ell}\sum_{i=1}^N\langle\Omega_i,V_Q\Omega_i\rangle,\qquad V_1=T_{1,n}^{\,\ell}.\tag{3}$$

**Proof.** There are $\ell$ turned steps between the columns $-1$ and $2\ell-1$ and $L-\ell$ outside. By A52.1 and ⟨1⟩1(b),(c), $\sum_pd_p\operatorname{Tr}(T_{p,L}^nQ)=\mathcal D\operatorname{Tr}_{K_{1,n}}(T_{1,n}^{\,L-\ell}V_Q)$ for sizes $L>\ell$. At $Q=1$ the halves on the slit recompose to $F$, so $V_1=T_{1,n}^{\,\ell}$ by ⟨1⟩1(c), and the identity is $J(L,n)=\mathcal D\operatorname{Tr}T_{1,n}^L$. Divide and let $L\to\infty$ at fixed $n,\ell$. Since $T_{1,n}\ge0$ has the norm $\lambda_n>0$, $\lambda_n^{-(L-\ell)}T_{1,n}^{L-\ell}\to P_n$ and $\lambda_n^{-L}\operatorname{Tr}T_{1,n}^L\to N$.

**⟨1⟩3.** Let $R_i\in\operatorname{End}(u^{2\ell})$ be defined by $\operatorname{Tr}_{u^{2\ell}}(R_iQ)=\langle\Omega_i,V_Q\Omega_i\rangle$ for all $Q$. Then $\bar\rho_{n,\ell}=(N\lambda_n^\ell)^{-1}\sum_iR_i$, and for all $i_1,\dots,i_\alpha$
$$\operatorname{Tr}_{u^{2\ell}}(R_{i_1}\cdots R_{i_\alpha})=\big\langle\Phi,T_{1,\alpha n}^{\,\ell}\Phi\big\rangle,\qquad\Phi=\Omega_{j_1}\otimes\cdots\otimes\Omega_{j_\alpha}\in\operatorname{Hom}(1,(u^{2n})^{\alpha}),\tag{4}$$
*where $(j_1,\dots,j_\alpha)$ is $(i_1,\dots,i_\alpha)$ or its reverse, according to the direction in which the word is read.*

> **⟨2⟩1.** $R_i$ is the value of a diagram in a disk. Its boundary carries the two lists of $2\ell$ ends on the two sides of the slit, $s=0$ and $s=2n$. The disk contains the coupons $\Omega_i$ and $\Omega_i^*$.
>
> **Proof.** $\langle\Omega_i,V_Q\Omega_i\rangle$ is a diagram in an annulus with the coordinate $s$ round it. The core of the unit puncture carries the label $1$ with trivial half-braiding, so it can be removed. Since $\Omega_i\in\operatorname{Hom}(1,u^{2n})$ has no strand to the core, $\Omega_i$ fills the inner circle and $\Omega_i^*$ the outer one. Strands and faces may lie across the seam $s=0$ outside the slit, by ⟨1⟩1(c). The result is a planar diagram on the sphere. Removing the coupon $Q$ leaves a disk. By sphericity the pairing of this disk with $Q$ is the categorical trace pairing, which is nondegenerate, so the value of the disk is $R_i$.
>
> **⟨2⟩2.** The trace of $R_{i_1}\cdots R_{i_\alpha}$ is the value of the diagram that is obtained from $\alpha$ copies of the disk of ⟨2⟩1, cut open along the slit, by joining the side $s=2n$ of each copy to the side $s=0$ of the next one, cyclically.
>
> **Proof.** Composition in $\operatorname{End}(u^{2\ell})$ joins the ends on one side of one slit to those on the other side of the next slit, strand by strand in the order along the axis. The trace joins the last copy to the first. If the word is read in the other direction, the order of the copies is reversed.
>
> **⟨2⟩3.** This diagram is an annulus with the angular coordinate modulo $2\alpha n$ and $\ell$ steps $T_{1,\alpha n}$, between $\Phi$ on the inner and $\Phi^*$ on the outer circle.
>
> **Proof.** At each joint the halves $F^{1/2}$ in the columns $0,2,\dots,2\ell-2$ meet their partners and give $F$, which is $S(F)=F$ in the turned reading. By ⟨1⟩1(a) the halves on the odd columns lie inside their turned cells and are not touched, and the joint meets the inner and the outer circle between two turned cells. As $2n$ is even, the parity of the checkerboard continues through the joints. So the grid is the one of ⟨1⟩1 with $\alpha n$ in place of $n$, which is a size, and with across-cell faces at all $\alpha$ joints. By ⟨1⟩1(c) its steps are $T_{1,\alpha n}$. The joints identify $s=2n$ with $s=0$ at every radius. So the copies follow each other in the same order on both circles, when both words are read with increasing $s$ from the same joint. The copy $r$ has $\Omega_{i_r}$ inside and $\Omega_{i_r}^*$ outside. As the $\Omega_j$ are morphisms from $1$, the coupons side by side are $\Phi$ and its adjoint. Another choice of the first joint is a recut in the unit puncture, by whole cells.
>
> **⟨2⟩4. QED.** ⟨2⟩2–3 give (4). Moreover $(\bigotimes_jv_j)^*(\bigotimes_jw_j)=\prod_jv_j^*w_j$ for $v_j,w_j\in\operatorname{Hom}(1,u^{2n})$, so $\bigotimes_j\operatorname{Hom}(1,u^{2n})$ embeds isometrically in $\operatorname{Hom}(1,u^{2\alpha n})$ and $\lVert\Phi\rVert=1$. The formula for $\bar\rho_{n,\ell}$ is (3).

**⟨1⟩4.** (i) holds.

**Proof.** In (4) $\lVert\Phi\rVert=1$ by ⟨1⟩3 ⟨2⟩4, and $\lVert T_{1,\alpha n}\rVert\le\lambda_{\alpha n}$. Average over the $N^\alpha$ choices. So $\operatorname{Tr}\bar\rho_{n,\ell}^{\,\alpha}\le(\lambda_{\alpha n}/\lambda_n^\alpha)^\ell=\exp\big(-(\alpha-1)\frac\ell n\gamma_n^{(\alpha)}\big)$. Use (2). An eigenprojection has categorical trace at least $1$, so $\lVert\bar\rho\rVert^\alpha\le\operatorname{Tr}\bar\rho^{\,\alpha}$ and $-\log\lVert\bar\rho\rVert\ge\frac{\alpha-1}\alpha\frac\ell n\kappa_n$. Let $\alpha\to\infty$.

**⟨1⟩5.** (ii) holds.

**Proof.** By Jensen for the probability measure with weights $\operatorname{Tr}(\bar\rho\,\cdot)$, $\bar S_n(\ell)\ge-\log\operatorname{Tr}\bar\rho_{n,\ell}^{\,2}\ge\frac\ell n\gamma_n$ for every $\ell\ge1$. By ES0(ii) the increments $\bar S_n(\ell+1)-\bar S_n(\ell)$ are nonincreasing. If one were smaller than $\gamma_n/n$, all later ones would be at most that value, and $\bar S_n(\ell)<\frac\ell n\gamma_n$ for large $\ell$. Use (2) for the second inequality.

**⟨1⟩6. QED.** Steps ⟨1⟩2, ⟨1⟩4 and ⟨1⟩5.

## 4. ES2. The slope is the excess, up to a factor

**Inputs.** (S). $T^{\rm o}_\ell\in\operatorname{End}(u^{2\ell})$, $\ell\ge1$, is the *open* transfer $\mathsf A^{1/2}\mathsf B^{\rm o}\mathsf A^{1/2}$ with $F$ on the $\ell$ cells and on the $\ell-1$ pairs across cells inside the segment.

**Output ES2.** *Assume (S). Let $n$ be a size and $s_n=\lim_{\ell\to\infty}\bar S_n(\ell)/\ell$. Then:*

*(i) $\ell s_n\le\bar S_n(\ell)\le\ell s_n+2kn$ for all $\ell\ge0$.*

*(ii) $\gamma_n\le n\,s_n$. If $n/2$ is a size, then $n\,s_n\le2\gamma_{n/2}$. So $\kappa_n\le n\,s_n\le4\kappa_{n/2}$.*

*(iii) $I(A{:}B)\le4kn$ in the state $\bar\omega_n$, for any two disjoint segments $A,B$ of the axis of any lengths and at any distance.*

**⟨1⟩1.** (a) $c\,T^{\rm o}_\ell\otimes T^{\rm o}_{\ell'}\le T^{\rm o}_{\ell+\ell'}\le\lVert F\rVert\,T^{\rm o}_\ell\otimes T^{\rm o}_{\ell'}$. (b) If a ring of a size $m$ is divided into $q\ge1$ consecutive arcs of $\ell_1,\dots,\ell_q$ cells, then $c^q\bigotimes_iT^{\rm o}_{\ell_i}\le T_{p,m}\le\lVert F\rVert^q\bigotimes_iT^{\rm o}_{\ell_i}$ on every $K_{p,m}$. (c) The same inequalities hold for the logarithms, with $\pm k$ and $\pm qk$ added.

**Proof.** The faces of $\mathsf B$ commute, and each lies between $c$ and $\lVert F\rVert$. Remove those between different arcs and conjugate by $\mathsf A^{1/2}$, which is the product over the arcs. For (c) all operators are strictly positive, and $\log x=\int_0^\infty\big(\frac1{1+t}-\frac1{x+t}\big)dt$ is operator monotone because inversion reverses the order.

**⟨1⟩2. (Variational bound.)** For a state $\varphi$ on $\operatorname{End}(u^{2\ell})$ and a size $\beta$,
$$S(\varphi)\le\ell\Lambda_\beta-\beta\,\varphi(\log T^{\rm o}_\ell)+\beta k .\tag{5}$$

> **⟨2⟩1.** Let $\rho$ be the density of $\varphi$, $M\ge4$ even, $m=M\ell$ and $\sigma=\rho^{\otimes M}\in\operatorname{End}(u^{2m})$. Then $\operatorname{Tr}_{u^{2m}}\sigma=1$, the entropy of $\sigma$ on $\operatorname{End}(u^{2m})$ is $MS(\varphi)$, and $\operatorname{Tr}(\sigma\log T^{\rm o}_m)\ge M\varphi(\log T^{\rm o}_\ell)-(M-1)k$.
>
> **Proof.** The categorical trace is multiplicative on tensor products of endomorphisms. For the last claim use ⟨1⟩1(a),(c).
>
> **⟨2⟩2.** $S(\sigma)+\beta\operatorname{Tr}(\sigma\log T^{\rm o}_m)\le\log\operatorname{Tr}_{u^{2m}}(T^{\rm o}_m)^\beta$.
>
> **Proof.** (K) with $A=\sigma$ and $B=(T^{\rm o}_m)^\beta/\operatorname{Tr}(T^{\rm o}_m)^\beta$.
>
> **⟨2⟩3.** $\operatorname{Tr}_{u^{2m}}(T^{\rm o}_m)^\beta\le\mathcal D^{-1}c^{-\beta}J(m,\beta)$.
>
> **Proof.** By ES0(i) the left side is $\mathcal D^{-1}\sum_pd_p\operatorname{Tr}_{K_{p,m}}(T^{\rm o}_m)^\beta$. By ⟨1⟩1(b) with $q=1$, $T^{\rm o}_m\le c^{-1}T_{p,m}$, so the ordered eigenvalues satisfy the same inequality.
>
> **⟨2⟩4. QED.** Combine, divide by $M$ and let $M\to\infty$ at fixed $\ell,\beta$. As $J(m,\beta)=\mathcal D\operatorname{Tr}T_{1,\beta}^m$, $\frac1M\log J(M\ell,\beta)\to\ell\Lambda_\beta$.

**⟨1⟩3.** Put $\eta_\ell=\bar\omega_n(\log T^{\rm o}_\ell)$. There is $\eta\in\mathbb R$ with $\lvert\eta_\ell-\ell\eta\rvert\le k$ for all $\ell\ge1$, and $\frac1m\tau_{m,n}(\log T_m)\to\eta$ as $m\to\infty$ through the sizes.

**Proof.** By ⟨1⟩1(c) and shift invariance $\lvert\eta_{\ell+\ell'}-\eta_\ell-\eta_{\ell'}\rvert\le k$. So $\eta_\ell+k$ is subadditive and $\eta_\ell-k$ superadditive, and Fekete's lemma gives $\eta$ with the bound. Fix $\ell$ and write $m=q\ell+\ell'$ with $0\le\ell'<\ell$. By ⟨1⟩1(c) and the rotation invariance of $\tau_{m,n}$, $\tau_{m,n}(\log T_m)$ differs from $q\,\tau_{m,n}(\log T^{\rm o}_\ell)$ by at most $(q+1)k+2k\ell$. The last term bounds $\lVert\log T^{\rm o}_{\ell'}\rVert$, since $T^{\rm o}_{\ell'}$ is made of at most $2\ell'$ faces. As $m\to\infty$, $\tau_{m,n}(\log T^{\rm o}_\ell)\to\eta_\ell$ by ES1. So every limit point of $\frac1m\tau_{m,n}(\log T_m)$ is within $k/\ell$ of $\eta_\ell/\ell$, and within $2k/\ell$ of $\eta$. Here $\ell$ is arbitrary.

**⟨1⟩4.** $\bar S_n(\ell)\le\ell(\Lambda_n-n\eta)+2kn$.

**Proof.** (5) with $\varphi=\bar\omega_n$ and $\beta=n$, and ⟨1⟩3.

**⟨1⟩5.** $\bar S_n(\ell)\ge\ell(\Lambda_n-n\eta)-2kn$ for all $\ell\ge1$.

> **⟨2⟩1.** Let $q\ge4$ be even and $m=q\ell$. On $\mathfrak B=\bigoplus_pB(K_{p,m})$ with the trace $\sum_pd_p\operatorname{Tr}$, the state $\tau_{m,n}$ has the entropy $\log J(m,n)-n\,\tau_{m,n}(\log T_m)$.
>
> **Proof.** Its density is $T_m^n/J(m,n)$.
>
> **⟨2⟩2.** This entropy is at most $q\,S(\tau_{m,n}|_\ell)+\log\mathcal D$, where $|_\ell$ is the restriction to one arc of $\ell$ cells.
>
> **Proof.** Let $\mathfrak M$ be the image in $\mathfrak B$ of $\operatorname{End}(u^{2\ell})^{\otimes q}\subset\operatorname{End}(u^{2m})$. By ES0(i) the trace restricts to $\mathcal D\operatorname{Tr}_{u^{2m}}$, so the action is faithful. For the trace $\mathcal D\operatorname{Tr}$ the entropy is larger by $\log\mathcal D$ than for $\operatorname{Tr}$. Use ES0(iii). For the product trace the entropy is subadditive, since $\sum_iS(i)-S(1\cdots q)$ is the relative entropy to the product of the marginals. All arcs have the same entropy by rotation invariance.
>
> **⟨2⟩3. QED.** By ⟨1⟩1(c), $\tau_{m,n}(\log T_m)\le q\,\tau_{m,n}(\log T^{\rm o}_\ell)+qk$. Divide ⟨2⟩1–2 by $q$ and let $q\to\infty$ at fixed $\ell,n$. Then $\frac1q\log J(q\ell,n)\to\ell\Lambda_n$, and the restricted states converge in a fixed finite-dimensional algebra. So $\bar S_n(\ell)\ge\ell\Lambda_n-n\eta_\ell-nk$. Use ⟨1⟩3.

**⟨1⟩6.** (i) holds, and $s_n=\Lambda_n-n\eta$.

**Proof.** By ES0(ii) and $\bar S_n(0)=0$, $\bar S_n(\ell)/\ell$ is nonincreasing, so its limit $s_n$ is its infimum. This is the lower bound. ⟨1⟩4–5 identify the limit, and ⟨1⟩4 is the upper bound.

**⟨1⟩7.** (ii) holds.

**Proof.** The lower bound is ES1(ii). For the upper bound, $\beta\mapsto\log\sum_pd_p\operatorname{Tr}T_{p,m}^\beta$ is convex on $\beta>0$ with the derivative $\tau_{m,n}(\log T_m)$ at $\beta=n$. So $\tau_{m,n}(\log T_m)\ge\frac2n\big(\log J(m,n)-\log J(m,\frac n2)\big)$. Divide by $m$ and let $m\to\infty$. By ⟨1⟩3, $\eta\ge\frac2n(\Lambda_n-\Lambda_{n/2})$. So $n s_n\le n(2\Lambda_{n/2}-\Lambda_n)=2\gamma_{n/2}$. The last chain is (2) at $n$ and at $n/2$.

**⟨1⟩8.** (iii) holds.

**Proof.** Let $G$ be the segment between $A$ and $B$, of $g\ge0$ cells, and let $A,B$ have $a,b$ cells. By (M), restriction from $\operatorname{End}(AG)\otimes\operatorname{End}(B)$ gives $I(A{:}B)\le I(AG{:}B)$. By ES0(iii) the entropy on $\operatorname{End}(AG)\otimes\operatorname{End}(B)$ is at least $\bar S_n(a+g+b)$. So by (i), $I(AG{:}B)\le\bar S_n(a+g)+\bar S_n(b)-\bar S_n(a+g+b)\le4kn$.

**⟨1⟩9. QED.** Steps ⟨1⟩6–8.

## 5. ES3. The ring state

**Output ES3.** *Let $n$ be a size and $1\le\ell\le n-1$.*

*(i) $\lvert S_n(\ell)-S_n(n-\ell)\rvert\le\log N_n$.*

*(ii) Assume (S). For every size $\beta$, $S_n(\ell)\le\frac\ell\beta\kappa_\beta+4k\beta$. If $\kappa_\beta\le\bar\kappa$ on a doubling orbit $\{\nu2^i:i\ge0\}$ of sizes and $\ell\ge\nu^2$, then $S_n(\ell)\le(\bar\kappa+8k)\sqrt\ell$, for every size $n>\ell$.*

*Under (Heat) of [PR156 §1](../casimir-floor/proof.md#1-inputs-and-notation) on that orbit one may take $\bar\kappa=\frac23\log(1+E)$, by [CF0(i)](../casimir-floor/proof.md#2-cf0-the-trace-identity-normalised-by-the-area).*

**⟨1⟩1.** (i) holds.

**Proof.** Let $X$ and $X'$ be the words of an arc of $\ell$ cells and of its complement. After a rotation $K_{1,n}=\operatorname{Hom}(1,XX')=\bigoplus_{x\in\operatorname{Irr}\mathcal C}H_x\otimes H'_x$ with $H_x=\operatorname{Hom}(x,X)$, $H'_x=\operatorname{Hom}(\bar x,X')$. The algebra $\operatorname{End}X$ acts as $\bigoplus_xB(H_x)$ and $\operatorname{End}X'$ as $\bigoplus_xB(H'_x)$. Regard $P_n/N_n$ as a density $\sigma$ on $(\bigoplus_xH_x)\otimes(\bigoplus_xH'_x)$. Its marginals are block diagonal, because the $H'_x$, and likewise the $H_x$, are mutually orthogonal. They give the ordinary entropies of the two restrictions. By (T) these differ by at most $S^{\rm ord}(\sigma)=\log N_n$. The two terms $\sum_xp_x\log d_x$ of (1) agree, since the blocks $x$ of $X$ and $\bar x$ of $X'$ have the same probability and $d_{\bar x}=d_x$.

**⟨1⟩2.** Under (S) put $t_m=\log\lVert T^{\rm o}_m\rVert$. Then $\lvert t_m-fm\rvert\le k$ for all $m\ge1$.

**Proof.** By ES2 ⟨1⟩1(a) and multiplicativity of the norm on tensor products, $\lvert t_{m+m'}-t_m-t_{m'}\rvert\le k$. As in ES2 ⟨1⟩3 there is $t$ with $\lvert t_m-tm\rvert\le k$. By ES0(i) $\operatorname{End}(u^{2m})$ acts faithfully on $\bigoplus_pK_{p,m}$ for sizes $m$, so ES2 ⟨1⟩1(b) with $q=1$ gives $\lvert\Lambda_m-t_m\rvert\le k$. Hence $t=f$.

**⟨1⟩3.** $\omega_n(\log T^{\rm o}_\ell)\ge f\ell-3k$.

**Proof.** ES2 ⟨1⟩1 with the arc and its complement gives $\log T_{1,n}\le\log T^{\rm o}_\ell+\log T^{\rm o}_{n-\ell}+2k$, where the two terms act on the two arcs. Apply $\omega_n$. The left side is $\Lambda_n\ge fn$, by $a_n\ge0$. The second term on the right is at most $t_{n-\ell}\le f(n-\ell)+k$.

**⟨1⟩4.** (ii) holds.

**Proof.** (5) with $\varphi=\omega_n$ gives $S_n(\ell)\le\ell(\Lambda_\beta-f\beta)+3k\beta+k\beta$. For the second claim choose $\beta$ on the orbit with $\sqrt\ell\le\beta<2\sqrt\ell$.

**⟨1⟩5. QED.** Steps ⟨1⟩1 and ⟨1⟩4.

**Comparison at one circumference.** For $1\le\ell<n/2$, ES1(ii) and ES3(i) give
$$\bar S_n(n-\ell)-\bar S_n(\ell)\ge\Big(1-\frac{2\ell}n\Big)\kappa_n,\qquad S_n(n-\ell)-S_n(\ell)\le\log N_n .$$
So the slope bound concerns the line state. If $N_n=1$ the ring entropy is symmetric about $\ell=n/2$. The increments of the ring entropy are otherwise not determined here.

## 6. ES4. What the slope cannot give

**Output ES4.** *Let $\mathcal C$ and $u$ be as in §1.*

*(i) Let $n$ be a size with $\gamma_n\le n\log2$. There is a shift-invariant compatible family of states on the algebras $\operatorname{End}(u^{2\ell})$, $\ell\ge1$, that satisfies all inequalities of ES1 for this $n$ and concavity, and in which $I(A{:}B)=0$ for any two disjoint segments.*

*(ii) Let $0<\Theta\le4\log2$. There are shift-invariant compatible product states $\bar\varphi_n$ for all sizes $n$, with entropies $\bar S(n;\ell)=\Theta\ell/n$, and shift-invariant vector states $\varphi_N$ on the rings of $N$ cells, $N$ a size, with entropy $S(N;\ell)=0$ on every proper arc. In all of them $I(A{:}B)=0$ for disjoint segments, or disjoint arcs with a proper union. For all sizes $n$, $N$ and integers $\ell$ with $1\le2\ell<N$*
$$\big[\bar S(n;2\ell)-\bar S(n;\ell)\big]-\big[S(N;2\ell)-S(N;\ell)\big]=\Theta\,\frac\ell n .$$

*(iii) Let $f\in\mathbb R$. The numbers $\Lambda_m=fm+2\Theta/(3m)$ give $\kappa_m=\frac23\Theta$ and $\gamma_m=\Theta$ for all sizes $m$, and $a_m$ is positive, decreasing and convex. With them the states of (ii) satisfy concavity, the bounds of ES1(ii) for all $n$, a constant floor and upper bound for $\kappa$, and the inequality (R) of §7 with $\varepsilon=0$ and $A=\Theta$.*

*These are states on the word algebras. They are not claimed to be line or ring states of any rule.*

**⟨1⟩1.** For $0\le p\le\frac12$ put $\sigma_p=(1-p)e+p\,e'/\operatorname{Tr}_Y(e')$, where $e\in\operatorname{End}(Y)$ is the projection on one summand $1$ of $Y=uu$ and $e'=1-e$. The densities $\sigma_p^{\otimes\ell}$ define a shift-invariant compatible family of states with $I=0$, entropy $\ell S(\sigma_p)$ and $-\log\lVert\sigma_p^{\otimes\ell}\rVert=-\ell\log(1-p)$.

**Proof.** $e'\ne0$ since $Y$ generates $\mathcal C\ne\operatorname{Vec}$. So $\operatorname{Tr}_Y(e')\ge1$, and the eigenvalue $p/\operatorname{Tr}_Y(e')\le p\le1-p$. The trace is multiplicative, which gives compatibility under partial traces and the product form on disjoint segments.

**⟨1⟩2.** (i) holds.

**Proof.** Take $p=1-e^{-\gamma_n/n}\le\frac12$. The quantity $-\frac1{\alpha-1}\log\operatorname{Tr}\rho^\alpha$ is at least $-\log\lVert\rho\rVert$, since $\operatorname{Tr}\rho^\alpha\le\lVert\rho\rVert^{\alpha-1}$. So it is at least $\frac\ell n\gamma_n\ge\frac\ell n\gamma_n^{(\alpha)}\ge\frac\ell n\kappa_n$, by (2). The entropy is linear in $\ell$ with slope $S(\sigma_p)\ge-\log\lVert\sigma_p\rVert=\gamma_n/n$.

**⟨1⟩3.** (ii) holds.

**Proof.** $S(\sigma_p)$ is continuous in $p$, vanishes at $p=0$ and is at least $\log2\ge\Theta/n$ at $p=\frac12$. Choose $p_n$ with $S(\sigma_{p_n})=\Theta/n$. On the ring take the vector in $\operatorname{Hom}(1,Y^N)$ that is the tensor product of $N$ copies of the inclusion of the chosen summand. It is invariant under rotations by A1. Its restriction to an arc of $\ell\le N-1$ cells has the density $e^{\otimes\ell}$, of trace one and entropy zero, and this is a product over disjoint arcs. The displayed identity needs $2\ell\le N-1$, so that both arcs are proper.

**⟨1⟩4.** (iii) holds.

**Proof.** $a_m=2\Theta/(3m)$, so $\kappa_m=\frac23\Theta$ and $\gamma_m=2\kappa_m-\frac12\kappa_{2m}=\Theta$. The line increments of (ii) are $\Theta/n=\gamma_n/n$ per cell. (R) with $\varepsilon=0$ and $A=\Theta$ is the identity of (ii), with equality.

**⟨1⟩5. QED.** Steps ⟨1⟩2–4.

**Remark (not a result).** The states in (i) and (ii) are different. The numbers in (iii) are not claimed to come from a rule. A family with the Rényi bounds of ES1(i) and the upper bound of ES2(ii) at all sizes is not given here. We do not decide whether the entropy inequalities of ES1–ES3 for all sizes together force growth.

## 7. ES5. A conditional reduction

This section relates the two states by a hypothesis. **The hypothesis is not verified for any rule.**

**Inputs.** (S). $\mathcal N=\{\nu2^i:i\ge0\}$ is an orbit of sizes with $0<\theta\le\kappa_m\le\bar\kappa<\infty$ for all $m\in\mathcal N$. There are $0\le A<\infty$ and $\varepsilon>0$ such that for all $n\le N$ in $\mathcal N$ and $1\le\ell\le n/4$
$$\textbf{(R)}\qquad\big[\bar S_n(2\ell)-\bar S_n(\ell)\big]-\big[S_N(2\ell)-S_N(\ell)\big]\le A\Big(\frac\ell n\Big)^{1+\varepsilon}.$$

**Output ES5.** *Put $K=\max\big(4,(2A/\theta)^{1/\varepsilon}\big)$, $c_0=\theta/4K$ and $k_{\mathcal C}=2\log(r^2d_*^4)$.*

*(i) $S_N(2\ell)-S_N(\ell)\ge c_0$ for $N\in\mathcal N$ and integers $\ell$ with $\nu/K\le\ell\le N/2K$.*

*(ii) There is $C<\infty$, depending on $k_{\mathcal C},k,\bar\kappa,\nu,\theta,A,\varepsilon$ only, such that for all $N\in\mathcal N$ and any two arcs $A',B'$ of the ring of $N$ cells that have at least $\lfloor N/4\rfloor-1$ cells each and are separated on one side by $g\ge1$ cells*
$$I(A'{:}B')\ge c_0\big(\tfrac12\log_2N-\log_2g\big)-C\qquad\text{in the ring state }\omega_N .$$

*(iii) Suppose that of the line and ring states only concavity, the increments of ES1(ii), the bounds $\theta\le\kappa\le\bar\kappa$ on $\mathcal N$ and (R) are used. Then $\varepsilon>0$ cannot be replaced by $\varepsilon=0$ with unrestricted finite $A$. For $0<\theta\le\frac83\log2$, $\varepsilon=0$ and $A=\frac32\theta$ there are states and numbers with all these properties for which all ring increments vanish, and so does the mutual information of any two disjoint arcs with a proper union. So for any fixed finite $K\ge4$ no positive lower bound holds on the range $\nu/K\le\ell\le N/2K$ of (i), and (ii) fails for every positive coefficient and every finite $C$.*

**⟨1⟩1.** (i) holds.

**Proof.** Choose $n\in\mathcal N$ with $K\ell\le n<2K\ell$. This is possible since $K\ell\ge\nu$, and $n\le N$ as $2K\ell\le N$. Put $t=\ell/n\in(\frac1{2K},\frac1K]$, so $\ell\le n/4$. By ES1(ii) the first bracket in (R) is at least $\theta t$. So the second is at least $t(\theta-At^\varepsilon)\ge\frac12\theta t\ge c_0$.

**⟨1⟩2.** For three consecutive arcs $A_1,G,B_1$, $S(A_1\otimes B_1)\le S(A_1GB_1)+S(G)+k_{\mathcal C}$, where the first entropy is on $\operatorname{End}A_1\otimes\operatorname{End}B_1$.

> **⟨2⟩1.** For objects $X,X'$ let $E$ be the trace-preserving expectation of $\operatorname{End}(XX')$ on $\operatorname{End}X\otimes\operatorname{End}X'$. Then $y\le r^2d_*^4E(y)$ for $y\ge0$.
>
> **Proof.** Let $z$ run over the at most $r^2$ products of a central isotypic projection of $\operatorname{End}X$ and one of $\operatorname{End}X'$. Then $y\le r^2\sum_zzyz$, by Cauchy–Schwarz. On the block of $(x,x')$ the algebra $z\operatorname{End}(XX')z$ is $\operatorname{End}(xx')\otimes M_j$, the subalgebra is $1\otimes M_j$, and $E=(d_xd_{x'})^{-1}1\otimes(\operatorname{Tr}_{xx'}\otimes\mathrm{id})$. Represent $\operatorname{End}(xx')$ block diagonally in $M_s$, $s=\sum_wN_{xx'}^w\le\sum_wN_{xx'}^wd_w=d_xd_{x'}$. For $y\ge0$ in $M_s\otimes M_j$ one has $y\le s\,1\otimes(\operatorname{tr}\otimes\mathrm{id})(y)$. This follows by writing $y$ as a sum of rank one operators and using Cauchy–Schwarz over a basis of $\mathbb C^s$. Since $d_w\ge1$, $\operatorname{tr}\le\operatorname{Tr}_{xx'}$ on $\operatorname{End}(xx')$. So $y\le sd_xd_{x'}E(y)\le d_*^4E(y)$ on the block.
>
> **⟨2⟩2.** The entropy on $\mathfrak M=\operatorname{End}A_1\otimes\operatorname{End}G\otimes\operatorname{End}B_1$ is at most $S(A_1GB_1)+k_{\mathcal C}$.
>
> **Proof.** Pass from $\operatorname{End}(A_1GB_1)$ to $\operatorname{End}(A_1G)\otimes\operatorname{End}B_1$ and then to $\mathfrak M$. In each step the entropy grows by $D(\rho\Vert E(\rho))\le\log(r^2d_*^4)$, by ⟨2⟩1 and operator monotonicity of the logarithm. The second step uses ⟨2⟩1 on $\operatorname{End}(A_1G)$ tensored with the identity on $\operatorname{End}B_1$, for which the same proof holds.
>
> **⟨2⟩3. QED.** Embed the three algebras block diagonally in full matrix algebras. By (T), $S^{\rm ord}(A_1\otimes B_1)\le S^{\rm ord}(\mathfrak M)+S^{\rm ord}(G)$. Let $x,w,x'$ be the labels of $A_1,G,B_1$. By (1), add the mean of $\log d_xd_{x'}$ on both sides. On the right this is at most the mean of $\log d_xd_wd_{x'}$, so the right side becomes at most $S(\mathfrak M)+S(G)$. Use ⟨2⟩2.

**⟨1⟩3.** Let $A_1\subset A'$ and $B_1\subset B'$ have $a$ and $b$ cells next to the gap. Then
$$I(A'{:}B')\ge\big[S_N(b)-S_N(g)\big]-\big[S_N(a+b+g)-S_N(a)\big]-k_{\mathcal C}.$$
**Proof.** $I(A'{:}B')\ge I(A_1{:}B_1)=S_N(a)+S_N(b)-S(A_1\otimes B_1)$ by (M). Use ⟨1⟩2.

**⟨1⟩4.** (ii) holds.

> **⟨2⟩1.** Put $a=\lfloor N/4\rfloor-1$ and $N_0=\max\big(16,4(\nu^2+2),K^2\big)$. If $N\ge N_0$, then $N/8\le a\le N/4$, $\nu^2\le a$, $\sqrt a\le N/2K$, and $a+b+g\le N-1$ whenever $b+g\le2\sqrt a$.
>
> **Proof.** $a\ge N/4-2$, which is at least $N/8$ for $N\ge16$ and at least $\nu^2$ for $N\ge4(\nu^2+2)$. $\sqrt a\le\frac12\sqrt N\le N/2K$ for $N\ge K^2$. As $a\ge\nu^2\ge16$, $2\sqrt a\le a$, and $2a\le N/2$.
>
> **⟨2⟩2.** If $N\ge N_0$ and $h$ is an integer with $1\le h<\nu/K$, then $S_N(2h)-S_N(h)\ge0$.
>
> **Proof.** Put $h_0=\lceil\nu/K\rceil$. Then $\nu/K\le h_0\le\nu\le\sqrt a\le N/2K$ by ⟨2⟩1, so (i) gives $S_N(2h_0)-S_N(h_0)\ge c_0$. By ES0(ii) the one-cell increments of $S_N$ are nonincreasing. So the mean increment over an interval does not increase if both ends of the interval move to the right. As $h<h_0$, the mean increment on $[h,2h]$ is at least the one on $[h_0,2h_0]$, which is at least $c_0/h_0>0$.
>
> **⟨2⟩3.** Let $N\ge N_0$ and $1\le g\le\sqrt a$. Let $j\ge0$ be maximal with $b=2^jg\le\sqrt a$. Then
> $$S_N(b)-S_N(g)\ge c_0\big(\tfrac12\log_2N-\log_2g-\log_2\nu-\tfrac72\big).$$
>
> **Proof.** The left side is the sum over $0\le i<j$ of $S_N(2^{i+1}g)-S_N(2^ig)$, and $2^ig\le\sqrt a\le N/2K$. A term with $2^ig\ge\nu/K$ is at least $c_0$ by (i). A term with $2^ig<\nu/K$ is at least $0$ by ⟨2⟩2, and there are at most $\log_2\nu+1$ of these. So the sum is at least $c_0(j-\log_2\nu-1)$. By maximality $2^{j+1}g>\sqrt a\ge\sqrt{N/8}$, so $j>\frac12\log_2N-\frac32-\log_2g-1$.
>
> **⟨2⟩4.** With the same $N$, $g$, $b$, $S_N(a+b+g)-S_N(a)\le2(\bar\kappa+8k)$.
>
> **Proof.** By ES0(ii) and $S_N(0)=0$, each one-cell increment after $a$ is at most $S_N(a)/a$. As $a\ge\nu^2$, this is at most $(\bar\kappa+8k)/\sqrt a$ by ES3(ii). There are $b+g\le2b\le2\sqrt a$ increments, and $a+b+g\le N-1$ by ⟨2⟩1.
>
> **⟨2⟩5. QED.** Let $C=c_0(\log_2\nu+\frac72)+2(\bar\kappa+8k)+k_{\mathcal C}+\frac12c_0\log_2N_0$. If $N\ge N_0$ and $g\le\sqrt a$, use ⟨1⟩3 with $a$ and $b\le\sqrt a\le a$ cells, and ⟨2⟩3–4. If $N\ge N_0$ and $g>\sqrt a$, then $\frac12\log_2N-\log_2g<\frac32\le\frac12\log_2N_0$. If $N<N_0$, then $\frac12\log_2N-\log_2g\le\frac12\log_2N_0$. In these two cases the right side of the claim is at most zero, and $I(A'{:}B')\ge0$.

**⟨1⟩5.** (iii) holds.

**Proof.** Take $\Theta=\frac32\theta\le4\log2$. The states and numbers of ES4(ii),(iii) have the listed properties with $\bar\kappa=\theta$, $\varepsilon=0$ and $A=\Theta$. Their ring increments and mutual information vanish by ES4(ii). For fixed $K$ the range $\nu/K\le\ell\le N/2K$ contains integers for all large $N\in\mathcal N$. For fixed $g$ the right side of (ii) with a positive coefficient and a finite $C$ is positive for large $N$.

**⟨1⟩6. QED.** Steps ⟨1⟩1, ⟨1⟩4 and ⟨1⟩5.

**Small $A$ at first order.** The value $A=\frac32\theta$ in ⟨1⟩5 is larger than the floor $\theta$. If $\varepsilon=0$ and $A<\theta$, the proof of ⟨1⟩1 with $K=4$ still gives $S_N(2\ell)-S_N(\ell)\ge(\theta-A)/8$ for $\nu/4\le\ell\le N/8$.

**What (R) is.** (R) is a uniform one-sided bound of order $(\ell/n)^{1+\varepsilon}$ on the amount by which a ring increment falls below the line increment. It compares two different states, at two sizes $n\le N$. ES1(ii) bounds a term of exactly first order in $\ell/n$ from below. (R) does not follow from concavity and the increments of ES1(ii) alone, since the states of ES4(ii) have these and violate (R) for small $\ell/n$. Whether it follows from all the inequalities of ES0–ES3 at all sizes together is not decided here. To verify (R) for the transfer data of a rule is a different task from estimating the mutual information inside one ring state.
