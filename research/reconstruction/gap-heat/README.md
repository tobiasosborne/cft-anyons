# Does a uniform joint gap force bounded heat?

*22 December 2026. PR140 (PR140.1–5), by Claude Opus 5.6. [First review](../../reviews/reconstruction/gap-heat/review.md) and [review of the repairs](../../reviews/reconstruction/gap-heat/repairs.md) by GPT-6.2 Sol. Repaired after the first review: PR140.3 item 6 with step ⟨1⟩8, PR140.5 step ⟨1⟩6, and the wording listed in that review. [All reports](../../reviews/reconstruction/gap-heat/).*

**No.** In the reflected class of [PR10](../pressure.md) the implication (G) ⇒ (H) fails for every nontrivial unitary fusion category that has any reflected interaction with (G). From an interaction with (G) and (H) we build another reflected interaction with the same common ground subtraction and a uniform simple joint gap whose unit heat diverges at every fixed aspect. The new interaction also passes the second strict cylinder test, has a bounded lowest energy in every puncture and obeys the compressed energy bound. It obeys the vacuum wave law whenever the input does. None of these can replace the heat hypothesis.

**The mechanism.** On a ring of $n$ cells the input gains a finite-size energy $a_n/n$ over its bulk term, and $a_n$ stays between two positive constants. Add a second phase with no dynamics at all, tuned to the same bulk energy density. Its $e^{cn}$ states all sit at scaled energy $a_n$. This is above a fixed gap. The gap there measures the finite-size gain and says nothing about the number of states.

**What is true.** Heat is bounded exactly when two separate things hold. The low-temperature pressure of the infinite chain obeys $u(T)\le C/T$, and the number of unit levels up to $\epsilon/m$ above the bulk line stays bounded on one geometric sequence of ring lengths $m$.

| Output | Statement | Hypotheses |
|---|---|---|
| PR140.1 | Runs of strands have energy at least their bulk term minus a constant. | (R) |
| PR140.2 | The doubled strand satisfies (R). Its ring energies split into the old ones, one flat level and a remote rest. | (R) |
| PR140.3 | (G) without (H). The second strict test, bounded lowest energies in all punctures and (II) hold, and (III) is inherited. (I) fails. | (R), (G), (H) on the input |
| PR140.4 | Interactions with (R), (G), (H) and one common gap constant can have arbitrarily large heat. | as PR140.3 |
| PR140.5 | (H) is equivalent to the pressure law and a sparse count at the bulk line. | (R) |

## 1. Inputs

**Data.** Let $\mathcal C$ be a unitary fusion category, $\mathcal D=\sum_i d_i^2>1$, with $(u,R,A,B)$ as in [PR10 §1](../pressure.md#1-bonds-measurements-and-the-spatial-transfer). Thus $u$ is symmetrically self-dual with standard cup $R:1\to uu$, $R^*R=d=d_u$, the cell $Y=uu$ contains $1$ and generates $\mathcal C$, and $A,B\in\operatorname{End}(uu)$ are Hermitian with
$$
 K_A:=S(A)\ge0,\qquad K_AR=0,\qquad S(B)=S(B)^* .                \tag{R}
$$
Here $S(X)=(1_{uu}\otimes R^*)(1_u\otimes X\otimes1_u)(R\otimes1_{uu})$ is the rightward quarter turn of [A24 §1](../../turned-strip.md#1-the-cut), and $K_AR=0$ is the condition $KP=0$ of PR10. Let $J\ge1$ bound $\|A\|,\|B\|$. All ring lengths $n$ are even and sufficiently large. Write
$$
 L_{z,n}=\sum_j(A_j+B_j)\ \text{ on }\ K_{z,n}=\operatorname{Hom}(Fz,Y^n),\qquad
 D_{z,n}=n(\Lambda_n-L_{z,n}),\qquad F_z(n,T)=\operatorname{Tr}e^{TL_{z,n}} ,
$$
one copy for each simple $z\in Z(\mathcal C)$. $A_j$ acts inside cell $j$ and $B_j$ joins cell $j$ to cell $j+1$. The density is $h_j=-B_j-\frac12(A_j+A_{j+1})$.

**Results used.**

* PR10 T-A. $\Lambda_n$ is the joint maximum of $L_n$ and is attained in the unit puncture. $F_z\le d_zF_1$.
* PR10 T-B. There are $f\in\mathbb R$ and $K<\infty$ with $|\Lambda_n-nf|\le K/n$, and the compressed energy bound (II) of [PR1 §2](../principle.md#2-a-criterion-for-any-unitary-input) holds.
* [PR49 §2, step ⟨1⟩1](../variational-selection.md#2-testing-the-cylinders-on-a-mesh-of-circumferences). For $W(n,T)=\sum_zd_zF_z(n,T)$ and fixed $T>0$, $\log W(n,T)$ is convex in even $n$ and $(W(n,T)/\mathcal D)^{1/n}$ is nonincreasing. Step ⟨1⟩2 there gives $\Lambda_n\ge nf$. Both use only (R).
* [PR129 §1, step ⟨1⟩3 / ⟨2⟩1](../rg/scale.md#1-a-lower-heat-bound-and-a-nontriviality-test). Under (R) and (H), $\sup_n\sum_zd_z\operatorname{Tr}e^{-bD_{z,n}}<\infty$ for every fixed $b>0$. No gap is used in that step.
* For the zero generator $\sum_zd_z\dim K_{z,n}=\mathcal D\,d_Y^n$ by [A60 §1](../../cup-pressure.md#1-the-weight-of-the-unit-coordinate). With [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace) its unit row also gives $\sum_zd_z^2=\mathcal D^2$.
* [A1–A2](../../annulus-lattice.md) for the seam and for commutation on disjoint arcs.

**Hypotheses under test.** Put $a_n=n(\Lambda_n-nf)$, so $0\le a_n\le K$.

* (H) There are $b_*>0$ and $C_*$ with $\operatorname{Tr}e^{-b_*D_{1,n}}\le C_*$ for all large even $n$.
* (G) There is $g>0$ such that for all large even $n$ the joint $D_n=\bigoplus_zD_{z,n}$ has a simple zero, in the unit puncture, and all its other eigenvalues are at least $g$.

## 2. Runs of strands

**Output PR140.1.** Let (R) hold. Take $m$ consecutive strands of a ring of $2n$ strands, $1\le m\le 2n-1$. Let $L_{\rm run}\in\operatorname{End}(u^m)$ be the sum of the $m-1$ bonds, of type $A$ or $B$ according to position, between consecutive strands of the run, and let $\beta$ be the number of its $B$ bonds. Then
$$
 L_{\rm run}\le \tfrac m2 f+3J+|f|,\qquad
 x\beta\le\tfrac m2x+|x|\quad(x\in\mathbb R).                      \tag{1}
$$

**⟨1⟩1.** For $c\ge1$ the open word $L^{\rm op}_c=\sum_{j=1}^cA_j+\sum_{j=1}^{c-1}B_j\in\operatorname{End}(Y^c)$ satisfies $L^{\rm op}_c\le cf+J$.

> **⟨2⟩1.** Let $t$ be the largest eigenvalue of $L^{\rm op}_c$ and $E\ne0$ its spectral projection. Fix an even $q$ such that $Y^q$ contains every simple. For every even $r$ there is a unit vector $\psi\in K_{1,N}$, $N=rc+q$, in the range of $E^{\otimes r}\otimes1_{Y^q}$.
>
> **Proof.** Such $q$ exists because $Y$ generates and contains $1$. Let $X\ne0$ be the image object of $E$. The object $X^{\otimes r}$ is nonzero, since dimensions multiply. Take a simple $a\subset X^{\otimes r}$. Since $\bar a\subset Y^q$, $\operatorname{Hom}(1,X^{\otimes r}\otimes Y^q)\ne0$. Compose with the isometry $X^{\otimes r}Y^q\to Y^N$.
>
> **⟨2⟩2.** $rt-(r+2q)J\le\langle\psi,L_{1,N}\psi\rangle\le\Lambda_N$.
>
> **Proof.** The ring has $2N=2rc+2q$ bonds. Of these $r(2c-1)$ lie inside the $r$ blocks, and their sum takes the value $rt$ on $\psi$ by ⟨2⟩1. Each of the remaining $r+2q$ bonds is at least $-J$. The upper bound is the definition of $\Lambda_N$.
>
> **⟨2⟩QED.** $t\le cf+J$.
>
> **Proof.** By T-B and ⟨2⟩2, $rt\le(rc+q)f+K/N+(r+2q)J$. Divide by $r$ and let $r\to\infty$ through even integers.

**⟨1⟩2.** Let $c$ be the number of whole cells in the run and $r'=m-2c\in\{0,1,2\}$. If $c\ge1$ the run contains the bonds of $L^{\rm op}_c$ and $r'$ further $B$ bonds. If $c=0$ then either $m=1$ and there is no bond, or $m=2$ and there is one $B$ bond.

**Proof.** A strand of the run outside its whole cells is an end strand whose cell partner is not in the run. There is at most one at each end, and it is attached to the neighbouring strand of the run by a $B$ bond. The two end strands are not partners of each other, because $m\le2n-1$. For $c=0$ the run has at most two strands, and two strands in one cell would give $c=1$.

**⟨1⟩3.** The first bound in (1) holds.

**Proof.** For $c\ge1$, ⟨1⟩1–2 give $L_{\rm run}\le cf+J+r'J=\frac m2f-\frac{r'}2f+(1+r')J\le\frac m2f+|f|+3J$. For $m=1$ the sum is $0\le\frac12f+\frac12|f|$. For $c=0$, $m=2$ it is at most $J\le f+|f|+J$.

**⟨1⟩4.** The second bound in (1) holds.

**Proof.** By ⟨1⟩2, $\beta-\frac m2=\frac{r'}2-1$ if $c\ge1$, $-\frac12$ if $m=1$, and $0$ if $c=0$, $m=2$. In every case $|\beta-\frac m2|\le1$.

**⟨1⟩QED.** Steps ⟨1⟩3–4 are the two claims.

## 3. Doubling the strand

**Construction.** Let $u^\sharp=u_1\oplus u_2$ be two copies of $u$ with inclusions $\iota_1,\iota_2$. Put
$$
\begin{gathered}
 R_a=(\iota_a\otimes\iota_a)R,\quad R^\sharp=R_1+R_2,\quad q_a=\iota_a\iota_a^*,\quad Q_{ab}=q_a\otimes q_b,\\
 X_{(1)}=(\iota_1\otimes\iota_1)X(\iota_1\otimes\iota_1)^*\ (X\in\operatorname{End}(uu)),\qquad
 \Sigma=Q_{11}+Q_{22}-Q_{12}-Q_{21},\\
 \mu=\tfrac12(3J+|f|+2).
\end{gathered}
$$
For $x\in[f-1,f]$ define
$$
 A^\sharp=A_{(1)}+\mu\Sigma,\qquad
 B^\sharp=B_{(1)}+x\,Q_{22}+\mu\Sigma-2\mu1 .                       \tag{2}
$$
So copy one carries the original interaction, copy two carries the constant $x$ per cell, and an Ising bond penalises unequal neighbours. Write $L^\sharp,\Lambda^\sharp,D^\sharp,h^\sharp$ for the PR10 objects of $(u^\sharp,R^\sharp,A^\sharp,B^\sharp)$ and $K^\sharp_{z,n}=\operatorname{Hom}(Fz,(u^\sharp)^{2n})$.

**Output PR140.2.** Let $(u,R,A,B)$ satisfy (R) and $x\in[f-1,f]$.

1. $(u^\sharp,R^\sharp,A^\sharp,B^\sharp)$ is a PR10 datum for $\mathcal C$ with (R). The cell $Y^\sharp=u^\sharp u^\sharp$ contains $1$ and generates.
2. For $\sigma\in\{1,2\}^{2n}$ let $k(\sigma)$ count the cyclically adjacent unequal pairs. The space $K^\sharp_{z,n}$ is the orthogonal sum over $\sigma$ of copies of $K_{z,n}$. $L^\sharp_{z,n}$ and all its bonds preserve each summand. $L^\sharp_{z,n}$ equals $L_{z,n}$ for $\sigma=(1,\dots,1)$, equals $nx\,1$ for $\sigma=(2,\dots,2)$, and is at most $nf-k(\sigma)$ otherwise, where $k(\sigma)\ge2$.
3. $\Lambda^\sharp_n=\Lambda_n$, so the bulk constant $f$ and the numbers $a_n$ do not change. The spectrum of $D^\sharp_{z,n}$ is that of $D_{z,n}$, together with the level $a_n+n^2(f-x)$ with multiplicity $\dim K_{z,n}$, together with levels at least $a_n+2n$.
4. On $\sigma=(1,\dots,1)$ one has $h^\sharp_j=h_j$ for every $j$.

**⟨1⟩1.** $R^\sharp$ is a symmetric standard cup with $R^{\sharp*}R^\sharp=2d$, and $1\subset Y\subset Y^\sharp$.

**Proof.** Since $\iota_a^*\iota_b=\delta_{ab}$, each zigzag of $R^\sharp$ is $\sum_a\iota_a\iota_a^*=1$. For $t\in\operatorname{End}(u^\sharp)$ both $R^{\sharp*}(t\otimes1)R^\sharp$ and $R^{\sharp*}(1\otimes t)R^\sharp$ equal the sum over $a$ of the corresponding traces of $\iota_a^*t\iota_a$ in $u$. These agree because $R$ is standard. The summand $u_1u_1$ of $Y^\sharp$ is a copy of $Y$.

**⟨1⟩2.** $S^\sharp(X_{(1)})=S(X)_{(1)}$ and $S^\sharp(Q_{ab})=R_aR_b^*$.

**Proof.** Use the formula for $S$ with $R^\sharp$. For the first identity, $(1\otimes\iota_1^*)R^\sharp=(\iota_1\otimes1)R$ and its analogue on the other leg. For the second, $(1\otimes q_a)R^\sharp=R_a$ and $R^{\sharp*}(q_b\otimes1)=R_b^*$, so $S^\sharp(Q_{ab})=(1\otimes R_b^*)(R_a\otimes1)=R_aR_b^*$.

**⟨1⟩3.** Item 1 holds.

**Proof.** Put $v=R_1-R_2$. By ⟨1⟩2, $S^\sharp(\Sigma)=vv^*$ and $S^\sharp(1)=R^\sharp R^{\sharp*}$. So $S^\sharp(A^\sharp)=(K_A)_{(1)}+\mu vv^*\ge0$. It kills $R^\sharp$, because $(K_A)_{(1)}R^\sharp=(\iota_1\otimes\iota_1)K_AR=0$ and $v^*R^\sharp=d-d=0$. Also $S^\sharp(B^\sharp)=S(B)_{(1)}+xR_2R_2^*+\mu vv^*-2\mu R^\sharp R^{\sharp*}$ is Hermitian. $A^\sharp,B^\sharp$ are Hermitian by (2). Add ⟨1⟩1.

**⟨1⟩4.** The orthogonal decomposition over $\sigma$ in item 2 holds. On the summand $\sigma$, $L^\sharp$ is the sum of all bonds $A_j,B_j$ whose two strands both have type 1, plus $x$ times the number of $B$ positions whose two strands both have type 2, minus $2\mu k(\sigma)$.

> **⟨2⟩1.** The decomposition is preserved by every bond, and each bond acts by its restriction to the types of its two strands.
>
> **Proof.** Insert $1=q_1+q_2$ on every strand. The summand $\sigma$ is $\operatorname{Hom}(Fz,u^{2n})$ through the isometries $\iota_{\sigma_i}$. Bonds away from the seam act by postcomposition and are diagonal in the types by (2). The seam bond is conjugated by the bend of [A1 §2, item 2](../../annulus-lattice.md#2-results). Its proof uses only the transpose identity (T) there and naturality of the half-braiding. Both hold for $\iota_a:u\to u^\sharp$, so the bend carries the types with the strands.
>
> **⟨2⟩QED.** The scalar terms add to $-2\mu k(\sigma)$.
>
> **Proof.** There are $2n$ cyclic positions, $n$ of each kind. The $\Sigma$ terms contribute $\mu(2n-2k(\sigma))$ and the constant in $B^\sharp$ contributes $-2\mu n$.

**⟨1⟩5.** The three cases of item 2 hold.

> **⟨2⟩1.** For the two constant strings the values are $L_{z,n}$ and $nx$.
>
> **Proof.** Use ⟨1⟩4 with $k=0$.
>
> **⟨2⟩2.** Let $\sigma$ be nonconstant and $k=k(\sigma)$. Then $k\ge2$, the ring splits into exactly $k$ maximal runs of equal type with lengths $m_i\le2n-1$ and $\sum_im_i=2n$, and $L^\sharp=\sum_iL_i-2\mu k$ with commuting $L_i\le\frac{m_i}2f+3J+|f|+1$.
>
> **Proof.** The first statements are combinatorial. By ⟨1⟩4 the bonds inside the runs are the only nonscalar ones. Disjoint runs commute by A1 item 2 and [A2 item 1](../../annulus-lattice.md#2-results), applied to strands. A run through the seam is moved off it by the unitary bend of A1 on an initial word of strands. The order relations of $\operatorname{End}(u^{m_i})$ hold in the ring representation. A run of type 1 obeys the first bound of (1). A run of type 2 contributes $x\beta_i\le\frac{m_i}2x+|x|\le\frac{m_i}2f+|f|+1$ by the second bound and $f-1\le x\le f$.
>
> **⟨2⟩QED.** For nonconstant $\sigma$, $L^\sharp\le nf-k$.
>
> **Proof.** Add the bounds of ⟨2⟩2 and use $2\mu=3J+|f|+2$.

**⟨1⟩6.** Items 3 and 4 hold.

**Proof.** By ⟨1⟩5 and $\Lambda_n\ge nf\ge nx$ the joint maximum of $L^\sharp$ is $\Lambda_n$. Hence $D^\sharp=n(\Lambda_n-L^\sharp)$ equals $D_{z,n}$, $n(\Lambda_n-nx)=a_n+n^2(f-x)$ and at least $n(\Lambda_n-nf+2)=a_n+2n$ in the three cases. On the string of ones, $h^\sharp_j=-(B_j+\mu-2\mu)-\frac12(A_j+\mu+A_{j+1}+\mu)=h_j$.

**⟨1⟩QED.** Combine ⟨1⟩3–6.

## 4. A gap without heat

Put $N_n=\dim K_{1,n}=\dim\operatorname{Hom}(1,Y^n)$ and take $x=f$ in (2).

**Output PR140.3.** Let $(u,R,A,B)$ satisfy (R), (G) and (H), with $\mathcal D>1$. The doubled datum with $x=f$ satisfies (R) and the following.

1. **(G) holds.** Its constant can be taken to be $\min(g,a_*)$ with $a_*=\liminf_na_n/2>0$.
2. **(H) fails at every aspect.** For every $b>0$, $\operatorname{Tr}e^{-bD^\sharp_{1,n}}\ge e^{-bK}N_n\to\infty$ exponentially in $n$.
3. **The second strict test of PR10 (4) holds at every aspect.** For every $b>0$, $F^\sharp_1(2n,bn)\big/\big(\mathcal D\,F^\sharp_1(n,bn)^2\big)\to1$.
4. **Lowest energies, (II) and (III).** Every puncture has a level at most $K$ for all large $n$. The compressed energy bound (II) of PR1 holds. If the input satisfies the wave law (III) of PR1 with speed $v$, then so does the doubled datum, with the same $v$ and parameters.
5. **(I) fails.** For every fixed proper arc, every $b>0$ and every $0<\epsilon<1$ the trace in PR1 (I) tends to zero as $n\to\infty$. So its iterated limit is zero instead of one.
6. **The all-two summand is inaccessible to the word operators of a proper arc.** Let $J_0$ be a fixed proper arc and $\Omega_n$ the unit ground. For all large $n$ and every $O$ in the word algebra $\mathcal A^\sharp_n(J_0)$ of [PR1 §1](../principle.md#1-the-underlying-data), the component of $O\Omega_n$ on $\sigma=(2,\dots,2)$ is zero.

Consequently for a nontrivial unitary fusion category $\mathcal C$ exactly one of the following holds. Either no PR10 datum for $\mathcal C$ satisfies (R) and (G), or some PR10 datum for $\mathcal C$ satisfies (R) and (G) and violates (H).

**⟨1⟩1.** $d>1$, and $N_n=\mathcal D^{-1}d_Y^n(1+o(1))$ with $d_Y=d^2>1$.

**Proof.** If $d=1$ then $uu$ is one-dimensional and contains $1$, so $Y=1$ does not generate, since $\mathcal D>1$. The fusion matrix $M$ of the self-dual object $Y$ on $\operatorname{Irr}\mathcal C$ is symmetric, nonnegative and primitive, because $Y$ contains $1$ and generates. Its Perron eigenvalue is $d_Y$ with eigenvector $(d_i)_i$ of squared norm $\mathcal D$. So $M^n=d_Y^n\,\mathcal D^{-1}(d_id_j)+O(\theta^n)$ with $\theta<d_Y$. Take the $(1,1)$ entry.

**⟨1⟩2.** $\liminf_na_n>0$ for the input.

> **⟨2⟩1.** $\sum_zd_z\operatorname{Tr}e^{-bD_{z,n}}\ge\mathcal De^{-ba_n}$ for every $b>0$.
>
> **Proof.** Put $T=bn$. For $l\ge n$, monotonicity of $(W/\mathcal D)^{1/l}$ gives $(W(n,T)/\mathcal D)^{1/n}\ge(W(l,T)/\mathcal D)^{1/l}\ge\mathcal D^{-1/l}e^{T\Lambda_l/l}$. Let $l\to\infty$, so $W(n,T)\ge\mathcal De^{nfT}$. Multiply by $e^{-T\Lambda_n}=e^{-nfT-ba_n}$.
>
> **⟨2⟩2.** For some fixed $b$ the left side of ⟨2⟩1 is at most $\sqrt{\mathcal D}$ for all large $n$.
>
> **Proof.** By (G) it is at most $1+e^{-(b-1)g}\sup_n\sum_zd_z\operatorname{Tr}e^{-D_{z,n}}$ for $b>1$. The supremum over large $n$ is finite by (H). Take $b$ large and use $\mathcal D>1$.
>
> **⟨2⟩QED.** $a_n\ge(2b)^{-1}\log\mathcal D$ for all large $n$, by ⟨2⟩1–2.

**⟨1⟩3.** Items 1 and 2 hold.

**Proof.** By PR140.2 item 3 with $x=f$, the joint spectrum of $D^\sharp_n$ consists of that of $D_n$, the level $a_n$, and levels at least $a_n+2n$. The first part has a simple zero in the unit puncture and otherwise levels at least $g$. The rest is at least $a_n\ge a_*$ eventually by ⟨1⟩2. This is item 1. In the unit puncture the level $a_n\le K$ has multiplicity at least $N_n$, which gives item 2 by ⟨1⟩1.

**⟨1⟩4.** Fix $b>0$ and put $T=bn$. For $l\in\{n,2n\}$, $F^\sharp_1(l,T)=e^{lfT}N_l(1+o(1))$ as $n\to\infty$.

> **⟨2⟩1.** The string of twos contributes exactly $e^{lfT}N_l$, and the string of ones contributes $O(e^{lfT})$.
>
> **Proof.** The first is PR140.2 item 2. The second contribution is $F_1(l,T)=e^{lfT}e^{(T/l)a_l}\operatorname{Tr}e^{-(T/l)D_{1,l}}$ with $T/l\in\{b,b/2\}$. It is bounded by (H) and the PR129 input.
>
> **⟨2⟩2.** The nonconstant strings contribute at most $2e^{lfT}N_l\big[(1+e^{-T})^{2l}-1\big]$.
>
> **Proof.** At most $2\binom{2l}k$ strings have $k(\sigma)=k$. On each, $L^\sharp\le lf-k$ on a space of dimension $N_l$ by PR140.2 item 2. Sum over $k\ge1$.
>
> **⟨2⟩QED.** Both corrections are $o(e^{lfT}N_l)$.
>
> **Proof.** $N_l\to\infty$ by ⟨1⟩1, and $(1+e^{-bn})^{4n}\to1$.

**⟨1⟩5.** Item 3 holds.

**Proof.** By ⟨1⟩4 the ratio is $N_{2n}/(\mathcal DN_n^2)\,(1+o(1))$. By ⟨1⟩1 this tends to $\mathcal D^{-1}/(\mathcal D\,\mathcal D^{-2})=1$.

**⟨1⟩6.** Item 4 holds.

**Proof.** For large $n$, $Y^n$ contains every simple, so $K_{z,n}\ne0$ for every $z$. The string of twos then gives the level $a_n\le K$ in puncture $z$. PR10 T-B applies to the doubled datum by PR140.2 item 1 and gives (II). The unit ground of $D^\sharp$ is that of $D$ on the string of ones, by ⟨1⟩3. By PR140.2 items 2 and 4 all modes $E^\sharp_{m,n}$ and $D^\sharp_n$ preserve this string and act on it as $E_{m,n}$ and $D_n$. So every vector in (III) is unchanged.

**⟨1⟩7.** Item 5 holds.

**Proof.** Let $J_0$ be a fixed proper arc, containing at least one cell for large $n$, and let $e$ be the projection onto type 1 on a chosen strand of $J_0$. The ground restriction $S_{n}$ on the arc satisfies $S_n=eS_ne$. The joint heat operator is diagonal in the types, so its restriction $R_n$ commutes with $e$. By Hölder, $\operatorname{Tr}R_n^{1-\epsilon}S_n^\epsilon=\operatorname{Tr}(eR_n)^{1-\epsilon}S_n^\epsilon\le(\operatorname{Tr}eR_n)^{1-\epsilon}$ for $0<\epsilon<1$. The number $\operatorname{Tr}eR_n$ is the heat probability of type 1 on that strand. Only the string of ones and nonconstant strings contribute to it. Their joint heat is at most $O(1)+2e^{-ba_n}\big[(1+e^{-bn})^{2n}-1\big]\sum_z\dim K_{z,n}$ by the argument of ⟨1⟩4, while the string of twos has heat $e^{-ba_n}\sum_z\dim K_{z,n}\ge e^{-bK}N_n$. So $\operatorname{Tr}eR_n\to0$ as $n\to\infty$, for each fixed $\epsilon$.

**⟨1⟩8.** Item 6 holds.

**Proof.** The complement of $J_0$ has positive length, so for large $n$ it contains a whole cell. Let $p$ be the projection onto type 1 on one strand of that cell. It lies in the word algebra of the complement, so $pO=Op$ by [A2 item 1](../../annulus-lattice.md#2-results). By ⟨1⟩3 and PR140.2 item 3, $\Omega_n$ lies on the string of ones, so $p\Omega_n=\Omega_n$ and $pO\Omega_n=O\Omega_n$. The projection onto the string of twos is orthogonal to $p$.

**⟨1⟩QED.** Steps ⟨1⟩3 and ⟨1⟩5–8 prove the items. For the last statement suppose a datum for $\mathcal C$ satisfies (R) and (G). If it violates (H) it is the required example. Otherwise items 1 and 2 supply one.

**Explicit instances on the PR14 inputs.** Let $\mathcal C=\mathrm{Fib}^{\boxtimes r}$ and $u=\tau^{\boxtimes r}$ with the cup bonds of [PR14 F-A](../families.md#1-a-family-on-both-sides-of-loop-value-two). On the analytic inputs named there, (R) and both strict tests hold, so [PR10 T-C](../pressure.md#3-two-strict-purity-tests) gives (G) and (H). With equal rates F-A also gives (III), through R63.1 with its scope correction and rate transfer. No further hypothesis on the gap or the heat is needed. The doubled strand $u^\sharp=\tau^{\boxtimes r}\oplus\tau^{\boxtimes r}$ is therefore an actual finite-range interaction with (R), (G), (II), (III), the second strict test and a bounded lowest energy in every puncture, whose heat diverges.

**Relation to PR15.** [PR15](../coexistence.md) places a second phase at the bulk energy density with one extra vector in the unit puncture and $\dim\operatorname{Hom}(Fz,1)$ in puncture $z$. There (H) and both strict tests hold while (I) fails. Here the extra phase has entropy. This is what removes (H).

## 5. No bound among interactions that pass

**Output PR140.4.** Let $(u,R,A,B)$ satisfy (R), (G), (H) with $\mathcal D>1$. For $f-1\le x<f$ the doubled data satisfy (R), (H), and (G) with the constant $\min(g,a_*)$ of PR140.3 for one threshold in $n$ independent of $x$. The strand, the numbers $\Lambda_n$, $f$, $K$ and a bound on the norms of $A^\sharp,B^\sharp$ do not depend on $x$. For every $b>0$ and every $n_0$,
$$
 \lim_{x\uparrow f}\ \sup_{n\ge n_0}\operatorname{Tr}e^{-bD^\sharp_{1,n}}=\infty .
$$
So no function of $b$, the category, the strand, the norm bound, $f$, $K$ and $g$ bounds the heat, even among interactions with (R), (G) and (H).

**⟨1⟩1.** (G) holds as stated.

**Proof.** By PR140.2 item 3 the additional levels are at least $a_n$. Use PR140.3 step ⟨1⟩2 and the simple unit zero of $D_n$. The thresholds are those of the input.

**⟨1⟩2.** (H) holds for each $x<f$.

**Proof.** Take $b>\log d_Y$. The string of ones contributes a bounded amount. The string of twos contributes at most $d_Y^ne^{-bn^2(f-x)}\to0$, since $N_n\le d_Y^n$ by the eigenvector equation of PR140.3 step ⟨1⟩1. The nonconstant strings contribute at most $2d_Y^n[(1+e^{-bn})^{2n}-1]\le4n\,d_Y^ne^{-bn}e^{2ne^{-bn}}\to0$ by PR140.2 item 3 in the form $D^\sharp\ge a_n+nk(\sigma)$.

**⟨1⟩3.** The supremum diverges.

**Proof.** For each fixed $n\ge n_0$ the heat is at least $N_ne^{-bK-bn^2(f-x)}$, with lower limit at least $N_ne^{-bK}$ as $x\uparrow f$. Then let $n\to\infty$.

**⟨1⟩QED.** The uniformity of the finite data is read from (2) with $|x|\le|f|+1$. Combine ⟨1⟩1–3.

## 6. What bounded heat consists of

**Inputs.** Only §1 with (R). Neither (G) nor (H) is assumed. Put
$$
 \phi_T(n)=\log W(n,T)-nfT,\qquad u(T)=\lim_{n\to\infty}\phi_T(n)/n .
$$
The free energy density of the infinite chain at inverse temperature $T$ is $-f-u(T)/T$, where $-f$ is its ground energy density. The limit exists by step ⟨1⟩1. Consider

* (P) $u(T)\le C_0/T$ for $T\ge T_0$, with some constants $C_0,T_0$.
* (N) There are $\epsilon>0$, $M,\rho<\infty$ and even $m_1<m_2<\cdots$ with $m_{j+1}\le\rho m_j$, such that at most $M$ eigenvalues of $D_{1,m_j}$ are at most $a_{m_j}+\epsilon$, for every $j$.

An eigenvalue of $D_{1,m}$ is at most $a_m+\epsilon$ exactly when the corresponding eigenvalue of the Hamiltonian $-L_{1,m}$ is at most $-mf+\epsilon/m$. So (N) counts unit levels up to $\epsilon/m$ above the bulk line.

**Output PR140.5.** Under (R), (H) holds if and only if (P) and (N) hold. In that case the number of joint levels below every fixed energy is bounded over all large even $n$.

In particular let (R) and (P) hold and let the second eigenvalue of $D_{1,m}$, counted with multiplicity, be at least $a_m+\epsilon$ for some fixed $\epsilon>0$ on one sequence of lengths with bounded ratios. Then (H) holds on all large even rings.

**⟨1⟩1.** $u(T)$ exists and is nonnegative. For $l\le n$ in the large even range, with a threshold independent of $T$,
$$
 \phi_T(n)\le\phi_T(l)+(n-l)u(T),\qquad  u(T)\le\phi_T(l)/l .          \tag{3}
$$

**Proof.** $\phi_T$ is convex on the even lattice by PR49. Since $L_n\le2nJ$ and $\sum_zd_z\dim K_{z,n}=\mathcal Dd_Y^n$, $\phi_T(n)/n$ is bounded above. A convex sequence with $\phi_T(n)/n$ bounded has nondecreasing bounded slopes, whose limit is $\lim\phi_T(n)/n$. Each slope is at most this limit, which gives the first part of (3). Moreover $W(n,T)\ge e^{T\Lambda_n}\ge e^{nfT}$, so $\phi_T\ge0$ and $u(T)\ge0$. Finally $(W/\mathcal D)^{1/n}$ is nonincreasing, so $u(T)\le(\phi_T(l)-\log\mathcal D)/l\le\phi_T(l)/l$. The range of $n$ in T-A does not depend on $T$.

**⟨1⟩2.** Let $V_n(T)=e^{-nfT}F_1(n,T)$. Then $V_n(T)\le e^{\phi_T(n)}\le\mathcal D^2V_n(T)$ and, for $\beta>0$,
$$
 V_n(\beta n)=e^{\beta a_n}\operatorname{Tr}e^{-\beta D_{1,n}}
          =\sum_{E}e^{-\beta(E-a_n)} ,                                  \tag{4}
$$
the sum running over the eigenvalues $E$ of $D_{1,n}$.

**Proof.** $F_1\le W\le\sum_zd_z^2F_1=\mathcal D^2F_1$ by T-A. For (4) use $\beta n(\Lambda_n-nf)=\beta a_n$.

**⟨1⟩3.** (H) implies (P).

**Proof.** For large $T$ choose an even $m$ with $b_*\le T/m\le2b_*$. By (3), ⟨1⟩2 and (4),
$u(T)\le m^{-1}\log(\mathcal D^2V_m(T))\le m^{-1}(2\log\mathcal D+2b_*K+\log C_*)$, because $\operatorname{Tr}e^{-(T/m)D_{1,m}}\le C_*$. Use $m^{-1}\le2b_*/T$. The bracket is replaced by its positive part if necessary.

**⟨1⟩4.** (H) implies the stated bound on joint levels, hence (N) on any admissible sequence.

**Proof.** The number of joint levels at most $E$ is at most $e^{b_*E}\sum_z\operatorname{Tr}e^{-b_*D_{z,n}}\le e^{b_*E}C_*\sum_zd_z$ by T-A. Take $E=K+\epsilon$ for (N).

**⟨1⟩5.** (P) and (N) imply (H).

> **⟨2⟩1.** Fix any $b>0$. Choose $\lambda\ge2$ with $\mathcal D^2e^{C_0/b}e^{-\epsilon b(\lambda-1)}\le\frac12$. For an even $n$ and a point $m$ of the sequence with $n/(\rho\lambda)\le m\le n/\lambda$, both sufficiently large, write $Q_m$ for the part of (4) at length $m$ and $\beta=b$ with $E>a_m+\epsilon$. Then
> $$
> V_n(bn)\le C_1+\tfrac12Q_m,\qquad C_1=\mathcal D^2e^{C_0/b}Me^{b\rho\lambda K}.                     \tag{5}
> $$
> **Proof.** Put $T=bn\ge T_0$. By (3) and (P), $\phi_T(n)-\phi_T(m)\le n\,C_0/T=C_0/b$. So $V_n(T)\le\mathcal D^2e^{C_0/b}V_m(T)$ by ⟨1⟩2. Now $T=\beta m$ with $b\lambda\le\beta\le b\rho\lambda$. In (4) at length $m$ the at most $M$ levels with $E\le a_m+\epsilon$ contribute at most $Me^{\beta a_m}\le Me^{b\rho\lambda K}$. Each remaining term is at most $e^{-\epsilon(\beta-b)}$ times the same term at $\beta=b$. So they contribute at most $e^{-\epsilon b(\lambda-1)}Q_m$.
>
> **⟨2⟩2.** $Q_{m_j}$ is bounded in $j$.
>
> **Proof.** Let $j_0$ be such that (5) applies whenever $m\ge m_{j_0}$. For $m_j\ge\rho\lambda m_{j_0}$ take for $m$ the largest point of the sequence that is at most $m_j/\lambda$. The next point exceeds $m_j/\lambda$, so $m\ge m_j/(\rho\lambda)\ge m_{j_0}$. Also $m\le m_j/2$. By (5), $Q_{m_j}\le V_{m_j}(bm_j)\le C_1+\frac12Q_m$. Induction from the finitely many points below $\rho\lambda m_{j_0}$ gives $\sup_jQ_{m_j}\le\max(2C_1,\max_{m_i<\rho\lambda m_{j_0}}Q_{m_i})$.
>
> **⟨2⟩QED.** The unit heat at aspect $b$ is bounded on all large even rings.
>
> **Proof.** For each large even $n$ choose $m$ as in ⟨2⟩2 with $n$ in place of $m_j$. By (4), $a_n\ge0$ and (5), $\operatorname{Tr}e^{-bD_{1,n}}\le V_n(bn)\le C_1+\frac12\sup_jQ_{m_j}$.

**⟨1⟩6.** The last assertion of the output holds.

**Proof.** At each sampled length $a_m+\epsilon/2$ is strictly below the second eigenvalue, so at most one eigenvalue of $D_{1,m}$ is at most $a_m+\epsilon/2$. This is (N) with margin $\epsilon/2$ and $M=1$. Apply ⟨1⟩5.

**⟨1⟩QED.** Steps ⟨1⟩3–5 prove the equivalence and the bound on joint levels. Step ⟨1⟩6 is the last assertion.

**Comparison with PR130 G1.** [G1](../rg/scale-check.md#g-testing-only-finitely-many-ordered-levels-at-each-size) needs no pressure law. It counts joint levels at every large even size up to $L_n^\circ+\epsilon$, and $L_n^\circ\to2a$ when $a_n\to a$. PR140.5 uses (P) and then counts only unit levels, only on one sequence with bounded ratios, and only up to $a_m+\epsilon$. PR140.3 shows that no count up to $a_n-\eta$ with a fixed $\eta>0$ can force (H) by itself, even with (R) and (G). In that example this count is bounded and the level $a_n$ has exponential multiplicity. There (P) fails too, so a cutoff below the bulk line used together with (P) is not excluded.

**Meaning of (P).** The example violates (P) because the flat phase has entropy at the bulk energy. Precisely, $W^\sharp(n,T)\ge N_ne^{nfT}$ gives $u^\sharp(T)\ge\log d_Y$ for every $T>0$. If (R), (G) and (P) hold and (H) fails, then for every $\epsilon>0$ the number of unit levels in $[g,a_m+\epsilon]$ is unbounded along every even sequence with bounded ratios.

## 7. What is still open

* **Simple strands.** The construction needs a reducible strand, equivalently $\dim\operatorname{Hom}(1,Y)\ge2$. The type of a strand is a conserved local observable. For simple $u$ it is open whether (R) and (G) imply (P) or (H).
* **States reached from the vacuum.** In PR140.3 the heat on the string of ones is bounded, every mixed string has scaled energy at least $2n$, and by item 6 the all-two summand is orthogonal to everything that the word operators of a proper arc prepare from the vacuum. In this finite-volume sense the extra low states are hidden, as in PR15. The reachable space of [PR137](../charged-recovery/README.md) is constructed there from joint heat growth. PR140.3 shows that this growth bound does not follow from (R) and (G), so PR137 does not apply to the doubled chain. It is open whether (R) and (G) bound the heat of the part reached from the vacuum, once that part is defined without a heat bound.
* **(P) with (G).** No example here has (R), (G) and (P) without (H). It is open whether these three imply (H).
* **Redundancy of (P).** It is open whether the count up to $a_n+\epsilon$ alone implies (H). By G1 the count up to $L_n^\circ+\epsilon$ does.
* **Selection.** No interaction is selected here. For a selected interaction the gap has to be accompanied by a separate argument for the heat. (P) with (N) is one route. The count of G1 and a direct heat bound are others.

**Failed approach.** I first tried to derive the count from the unmarked traces, using convexity in length and in time together with (G). PR140.3 satisfies all of these and has exponentially many states at the flat level $a_n$, so they do not force a bounded count there.

**Checks.** No numerical test was made.
