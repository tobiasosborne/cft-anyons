# How rare can a thermally rare event be in the vacuum of a turned rule?

*23 December 2026. PR169, first part (TC1, TC2), by Claude Opus 5.6. [Guide and status](README.md) · [Nearby sizes](nearby-sizes.md) · [Marks](marks.md) · [Real time](real-time.md)*

**Question.** Take one positive local rule with exact quarter turn, for an arbitrary nontrivial unitary fusion category. Compare its vacuum on a large ring or on the plane with the thermal state of a smaller ring, on half of the smaller ring. Is there a bound that does not depend on the size of the large ring?

**Idea.** Read a ring of $l$ cells with space as time. A patch on $k$ cells is one operator $V$ and each empty cell is one operator $S\ge0$, so a marked trace is $\operatorname{Tr}(VS^{l-k})$. Cauchy–Schwarz glues $V$ to its mirror image and closes the result on a ring of $n\ge2k$ cells,
$$|\operatorname{Tr}VS^{l-k}|^2\le\operatorname{Tr}(S^{n-2k}V^*V)\,\operatorname{Tr}S^{2l-n}.$$
Repeating the mark periodically in time and taking roots removes every extensive factor. A unital positive map then bounds the mirror amplitude by a trace with the reduced thermal density.

## 1. Inputs

**Category and rule.** $\mathcal C$ is a unitary fusion category with $\mathcal D=\sum_id_i^2>1$. The labels $p,w$ run over the simple objects of $Z(\mathcal C)$, $d_p\ge1$, and $\mathsf F$ is the forgetful functor. The rule is that of [PR151 VR0(iv)](../vacuum-return/closed.md#1-families-of-transfers). The strand $u$ is symmetrically self-dual with $uu$ generating and containing $1$, and $F\in\operatorname{End}(uu)$ satisfies $F\ge0$, $S(F)=F$ for the quarter turn $S$. On $K_{p,l}=\operatorname{Hom}(\mathsf Fp,u^{2l})$ let $\mathsf A$, $\mathsf B$ be the products of $F$ over the pairs inside cells and across cells, $T_{p,l}=\mathsf A^{1/2}\mathsf B\mathsf A^{1/2}$, and assume $T_l=\bigoplus_pT_{p,l}\ne0$ for every even $l\ge4$. **A size is an even integer at least 4.**

**Notation.** $Z_p(l,m)=\operatorname{Tr}T_{p,l}^m$, $\lambda_l=\|T_l\|$, $\Lambda_l=\log\lambda_l$, $q_l(m)=\lambda_l^{-m}Z_1(l,m)$. $\operatorname{Tr}_p$ and $\|\cdot\|_p$ refer to $K_{p,l}$. $T^0=1$. $\mathcal N=\{\nu2^i:i\ge0\}$ is a doubling orbit of sizes and $1+\varepsilon_n=Z_1(n/2,n)\lambda_n^{-n/2}$ for $n\in2\mathcal N$. **(Heat)** means $\varepsilon_n\le E<\infty$ for all $n\in2\mathcal N$. Put $g=\log(1+E)$. Logarithms are natural.

**Marks.** A mark on $k$ cells is a coupon $X\in\operatorname{End}(u^{\otimes2k})$. The same coupon acts on every ring with at least $k$ cells. Its reflection is $X^{\rm r}=(X^*)^\vee$. The map $X\mapsto X^{\rm r}$ is an antilinear star automorphism up to the reversal of the order of tensor factors. In particular $0\le X\le1$ gives $0\le X^{\rm r}\le1$.

**Arrays.** An array $\mathbf X$ of height $m$ on $k$ cells is a finite sum $\sum_ac_aT^{m_{a,0}}X_{a,1}T^{m_{a,1}}\cdots X_{a,j}T^{m_{a,j}}$ of marks on the same $k$ cells, with integers $m_{a,i}\ge0$ and $\sum_im_{a,i}=m$ for each $a$. It defines an operator $\mathbf X_l$ on each ring. Its *double* $\mathbf X^{(2)}$ on $2k$ cells is $\sum_{a,b}c_a\bar c_b$ times the array with the rows $X_{a,i}$ on cells $1..k$ and the rows $X_{b,i}^{\rm r}$ on cells $k{+}1..2k$, each at its own height. For one row it is $T^{m_0}(X\otimes X^{\rm r})T^{m_1}$. Doubling respects products and adjoints of arrays.

| Input | Statement used |
|---|---|
| [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace), and [A78.1](../../present-dimensions.md#1-the-change-of-trace-coordinates-and-double-crossings) for the entry bounds, listed in [PR10 T-A](../pressure.md#1-bonds-measurements-and-the-spatial-transfer) and used in [VR6 ⟨1⟩1](../vacuum-return/limits.md#3-what-relabelling-symmetries-can-add) | For a diagram on the torus with trace vectors $f$ (time up) and $\tilde g$ (space as time), $f=C^{-1}\tilde g$, with $(C^{-1})_{1w}=d_w/\mathcal D$ and $\lvert(C^{-1})_{pw}\rvert\le d_pd_w/\mathcal D$ |
| A52.1 ⟨1⟩1, for general coupons and the seam. [A52.2](../../turned-ring.md#2-a-positive-transfer-in-the-other-direction) ⟨1⟩3 and [PR11 W1](../windows.md#1-a-quantitative-change-of-circumference) ⟨1⟩2 ⟨2⟩2 carry out related reflections on other grids | The adjoint of a turned band reverses the order of its columns and inverts its passages through the seam, on the same turned space. For a symmetrically self-dual strand it is the turn of the spatially reflected band, with coupons $X^{\rm r}$ at unchanged height |
| [A1](../../annulus-lattice.md#1-setting) with its Input (S), [A2](../../annulus-lattice.md#2-results) | The unitary spherical dual functor, the unitary bend $L$, and whole-cell rotations. The rotations commute with $T_{p,l}$ and move marks |
| [VR0](../vacuum-return/closed.md#1-families-of-transfers) | (Turn) at all pairs of sizes, $Z_1(l,m)=\mathcal D^{-1}\sum_wd_wZ_w(m,l)$. $\lambda_l$ is an eigenvalue of $T_{1,l}$. $Q_n(n)=\mathcal Dq_n(n)$ for $Q_n(m)=\lambda_n^{-m}\sum_pd_pZ_p(n,m)$ |
| [PR160 Output B](../intermediate-sizes/progression.md#1-inputs-and-a-convex-bulk-term) | $f=\lim\Lambda_l/l$ is finite, and $h(l)=\Lambda_l-fl$ is $\ge0$, nonincreasing and convex on the sizes |
| [CF0(i)](../casimir-floor/proof.md#2-cf0-the-trace-identity-normalised-by-the-area) of PR156, [VR4(i)](../vacuum-return/limits.md#1-the-set-of-limits) | Under (Heat), $0\le\kappa_n:=nh(n)\le\frac23g$ on $\mathcal N$, and $Q_n(2^{-j}n)\le\mathcal D(1+E)^{1+2^{j+1}/3}$ if $j\ge1$, $2^{-j}n\in\mathcal N$ |
| Müller-Lennert, Dupuis, Szehr, Fehr, Tomamichel, [arXiv:1306.3142v4](https://arxiv.org/abs/1306.3142), Definition 2 (p. 7), Theorem 5 (p. 8), Theorem 7 (p. 10) | For density matrices the sandwiched divergence $\tilde D_\alpha$ is nondecreasing in $\alpha\ge\frac12$ and tends to the relative entropy as $\alpha\to1$. $\tilde D_2(\rho\|h)=\log\operatorname{Tr}\rho h^{-1/2}\rho h^{-1/2}$ and $\tilde D_{1/2}(\rho\|h)=-2\log\|\sqrt\rho\sqrt h\|_1$ |

$\operatorname{End}(u^{2k})$ is embedded in one matrix algebra when the last input is used. The central weights of another faithful trace cancel in these expressions.

**States.** The *thermal state* is $\omega_{n,m}(X)=\operatorname{Tr}_1(T_n^mX)/Z_1(n,m)$ on the **unit** puncture. It is not the ground state of the ring. $\varphi_l$ is the vector state of a unit vector $\Omega_l$ in **any** puncture with $T_l\Omega_l=\lambda_l\Omega_l$. A *plane vacuum* is a pointwise limit of such $\varphi_l$ as $l\to\infty$, on the union of the algebras $\operatorname{End}(u^{2k})$ of finite boxes. No uniqueness is assumed.

## 2. Two rings and one patch

**Lemma 1.** *Let $n,l,2l-n$ be sizes, $2k\le n$, $k\le l$, and let $\mathbf X$ be an array of even height $m\ge4$ on $k$ cells. Then $\operatorname{Tr}_1\mathbf X_n^{(2)}\ge0$ and*
$$|\operatorname{Tr}_p\mathbf X_l|\le d_p\,\big(\operatorname{Tr}_1\mathbf X^{(2)}_n\big)^{1/2}Z_1(2l-n,m)^{1/2}.\tag{1}$$

⟨1⟩1. For each $w$ there are operators $S\ge0$ and $V$ on $\operatorname{Hom}(\mathsf Fw,u^{2m})$, independent of $l$ and $n$, such that the turned traces of $\mathbf X_l$ and $\mathbf X^{(2)}_n$ are $\tilde g_w(\mathbf X_l)=\operatorname{Tr}(VS^{l-k})$ and $\tilde g_w(\mathbf X_n^{(2)})=\operatorname{Tr}(S^{n-2k}V^*V)$.

> ⟨2⟩1. Number the columns of faces so that those inside cells are even and those between cells are odd, and cut the torus along odd columns. An empty cell gives $S=\tilde{\mathsf B}^{1/2}\tilde{\mathsf A}\tilde{\mathsf B}^{1/2}\ge0$, with $\tilde{\mathsf A},\tilde{\mathsf B}$ the products of $F$ on an even and an odd column. **Proof.** In the turned reading each face is $S(F)=F\ge0$. Write a face on a cut as the square of its positive root **in this reading**, one root on each side.
>
> ⟨2⟩2. The $k$ marked cells give one operator $V$, linear in $\mathbf X$. **Proof.** Each row is a coupon on the $2k$ strands of these cells, at a time cut between the two roots, **in the original reading**, of the faces inside the cells. It lies strictly between the two cuts that bound the patch, also when no cell is empty. The two splittings concern faces in columns of different parity, so it is not used that the turn fixes $F^{1/2}$. All terms have the same height, hence the same turned space.
>
> ⟨2⟩3. $V^*$ is the strip with the rows $X^{\rm r}$ at the same heights and conjugate coefficients. **Proof.** The second row of the table. Put the seam of the turned puncture between two layers, away from every coupon of every term. The adjoint inverts the passages through it. Reflection in a cut preserves the parity of the columns. The reflected face is $F^{\rm r}=(F^*)^\vee=S^2(F)=F$, and $(F^{1/2})^{\rm r}=(F^{\rm r})^{1/2}=F^{1/2}$.
>
> ⟨2⟩4. QED. **Proof.** In $V^*V$ the two roots at the common cut multiply to $F$, and coefficients multiply to $c_a\bar c_b$. So $V^*V$ is the strip of $2k$ cells carrying $\mathbf X^{(2)}$, and $S^{n-2k}$ adds the empty cells.

⟨1⟩2. $|\operatorname{Tr}VS^{l-k}|^2\le\operatorname{Tr}(S^{n-2k}V^*V)\operatorname{Tr}S^{2l-n}$. **Proof.** $j=\frac n2-k\ge0$ and $l-\frac n2>0$ are integers. Apply Cauchy–Schwarz for the Hilbert–Schmidt norm to $\operatorname{Tr}(VS^j\cdot S^{l-n/2})$.

⟨1⟩3. QED. **Proof.** Row $p$ of $f=C^{-1}\tilde g$ gives $|\operatorname{Tr}_p\mathbf X_l|\le d_p\sum_w\frac{d_w}{\mathcal D}|\tilde g_w(\mathbf X_l)|$. Insert ⟨1⟩2 and use Cauchy–Schwarz over $w$ with the weights $d_w/\mathcal D$. By the unit row of $C^{-1}$ the two sums are $\operatorname{Tr}_1\mathbf X_n^{(2)}$ and $Z_1(2l-n,m)$. All $\tilde g_w(\mathbf X^{(2)}_n)\ge0$. ∎

**Lemma 2 (reflection in the unit puncture).** *On $K_{1,l}=\operatorname{Hom}(1,u^{2l})$, $\mathsf Jv=(v^*)^\vee$ is an antiunitary involution with $\mathsf JW\mathsf J=W^{\rm r}$ for $W\in\operatorname{End}(u^{2l})$, and it commutes with $T_{1,l}$. Hence $\operatorname{Tr}_1\mathbf X_l^{\rm r}=\overline{\operatorname{Tr}_1\mathbf X_l}$ for every array $\mathbf X$ of any height on $j\le l$ cells, where $\mathbf X^{\rm r}$ has the reflected rows and conjugate coefficients.*

⟨1⟩1. The first claims. **Proof.** By Input (S) of A1, $(f^\vee)^*=(f^*)^\vee$ and $(fg)^\vee=g^\vee f^\vee$, and symmetric self-duality gives $f^{\vee\vee}=f$. So $\mathsf J^2=1$, $\mathsf J(Wv)=(v^*W^*)^\vee=W^{\rm r}\mathsf Jv$, and $(\mathsf Jv)^*\mathsf Jw=v^\vee(w^*)^\vee=(w^*v)^\vee=w^*v$.

⟨1⟩2. $\mathsf J$ commutes with $T_{1,l}$.

> ⟨2⟩1. $\mathsf J$ permutes the faces that avoid the seam, inside cells and across cells separately. **Proof.** The face on strands $i,i+1$ goes to $F^{\rm r}=F$ on strands $2l-i,2l-i+1$, and $i,2l-i$ have the same parity.
>
> ⟨2⟩2. $\mathsf J$ fixes the face across the seam. **Proof.** Let $L$ bend the first strand to the last place. In the unit puncture $\mathsf JL\mathsf J=L^{-1}$, since reflection exchanges the left and right bends, which use the same symmetric cup. The seam face is $L^{-1}(1\otimes F)L$ and goes to $L(F\otimes1)L^{-1}$. These agree because $L^2(F\otimes1)L^{-2}=1\otimes F$ by A1 items 2 and 3.
>
> ⟨2⟩3. QED. **Proof.** So $\mathsf J$ commutes with $\mathsf A$, $\mathsf B$ and $\mathsf A^{1/2}\mathsf B\mathsf A^{1/2}$.

⟨1⟩3. QED. **Proof.** $\mathsf J\mathbf X_l\mathsf J$ is $\mathbf X^{\rm r}$ placed on the last $j$ cells. A whole-cell rotation moves it to any other place and commutes with $T_{1,l}$. An antiunitary conjugates traces. ∎

**Lemma 3 (roots in time).** *Let $n,l,2l-n$ be sizes, $2k\le n$, $k\le l$, $m\ge1$ an integer.*

*(i) For every array $\mathbf X$ of height $m$ on $k$ cells and every $p$, $\|\mathbf X_l\|_p\le\|\mathbf X^{(2)}_n\|_1^{1/2}\lambda_{2l-n}^{m/2}$.*

*(ii) For $0\le A\in\operatorname{End}(u^{2k})$, $\|T_l^{m/2}AT_l^{m/2}\|_p\le\|T_n^{m/2}(A\otimes A^{\rm r})T_n^{m/2}\|_1^{1/2}\lambda_{2l-n}^{m/2}$.*

⟨1⟩1. (i). **Proof.** For $N\ge2$, $\|\mathbf X_l\|_p^{2N}\le\operatorname{Tr}_p(\mathbf X_l\mathbf X_l^*)^N$, the trace of an array of height $2mN$ with double $(\mathbf X^{(2)}\mathbf X^{(2)*})^N$. By (1) it is at most $d_p[\operatorname{Tr}_1(\mathbf X_n^{(2)}\mathbf X_n^{(2)*})^N]^{1/2}Z_1(2l-n,2mN)^{1/2}$. Take $2N$th roots and $N\to\infty$ at fixed sizes.

⟨1⟩2. (ii). **Proof.** The operator $R_l$ on the left is positive and $\operatorname{Tr}_pR_l^N=\operatorname{Tr}_p(T_l^mA)^N$. The double of $(T^mA)^N$ has the trace $\operatorname{Tr}_1(T_n^m(A\otimes A^{\rm r}))^N$. Apply (1) for even $N\ge4$ and take $N$th roots.

⟨1⟩3. QED. **Proof.** ⟨1⟩1–2. ∎

## 3. The bound against the thermal state

**Lemma 4 (a mirror amplitude is at most a thermal square).** *Let $\mathfrak M$ be a finite-dimensional $C^*$-algebra with a faithful trace $\operatorname{Tr}$, $h\in\mathfrak M$ positive and invertible, $\operatorname{Tr}h=1$. Let $B(X,Y)$ be a sesquilinear form on $\mathfrak M$, linear in $X$, with $B(X,Y)\ge0$ for $X,Y\ge0$, $B(X,Y)=\overline{B(Y,X)}$ and $B(X,1)=\operatorname{Tr}(hX)$. Then $B(X,X)\le\operatorname{Tr}(h^{1/2}X^*h^{1/2}X)$.*

⟨1⟩1. $\langle Y,X\rangle=\operatorname{Tr}(h^{1/2}Y^*h^{1/2}X)$ is an inner product, and $B(X,Y)=\langle Y,\Phi(X)\rangle$ defines a self-adjoint linear map $\Phi$. **Proof.** $h$ is invertible and $B$ is Hermitian.

⟨1⟩2. $\Phi$ is positive and unital. **Proof.** For $X,Y\ge0$, $\operatorname{Tr}(h^{1/2}Yh^{1/2}\Phi(X))\ge0$, and $h^{1/2}Yh^{1/2}$ runs over all positive elements. Also $\langle Y,\Phi(1)\rangle=\overline{B(Y,1)}=\operatorname{Tr}(hY^*)=\langle Y,1\rangle$.

⟨1⟩3. QED. **Proof.** A unital positive map is a contraction in operator norm (Russo–Dye), so its eigenvalues have modulus at most one. By ⟨1⟩1 it is then a contraction of this Hilbert space. ∎

**Output TC1.** *Let $n$ be a size, $2k\le n$, $m\ge1$ an integer, and $\hat Z(n,m)=e^{-fnm}Z_1(n,m)=e^{mh(n)}q_n(m)$. Let $\varphi$ be a top vector state $\varphi_l$ with $l\ge n$ a size, in any puncture, or a plane vacuum. Let $\rho,h$ be the densities of $\varphi$, $\omega_{n,m}$ on $\operatorname{End}(u^{2k})$, the marks on $k$ consecutive cells. Then*

*(i) for all $A\ge0$ in $\operatorname{End}(u^{2k})$*
$$\varphi(A)^2\le\hat Z(n,m)\,\omega_{n,m}(A\otimes A^{\rm r})\le\hat Z(n,m)\operatorname{Tr}(h^{1/2}Ah^{1/2}A)\le\hat Z(n,m)\,\omega_{n,m}(A^2);$$

*(ii) $S(\varphi\|\omega_{n,m})\le\tilde D_2(\varphi\|\omega_{n,m})\le\log\hat Z(n,m)$;*

*(iii) under (Heat), $\log\hat Z(n,\beta n)=\beta\kappa_n+\log q_n(\beta n)$ for $n,\beta n\in\mathcal N$. At $\beta=1$ and $n\in2\mathcal N$ this is at most $\frac53\log(1+E)$.*

⟨1⟩1. $\varphi_l(A)^2\le\hat Z(n,m)\,\omega_{n,m}(A\otimes A^{\rm r})\,e^{m(h(2l-n)-2h(l))}$, and the last factor is at most one.

> ⟨2⟩1. $\varphi_l(A)\le\lambda_l^{-m}\|T_l^{m/2}AT_l^{m/2}\|_p$. **Proof.** $T_l\Omega_l=\lambda_l\Omega_l$.
>
> ⟨2⟩2. $\|T_n^{m/2}(A\otimes A^{\rm r})T_n^{m/2}\|_1\le Z_1(n,m)\,\omega_{n,m}(A\otimes A^{\rm r})$. **Proof.** The norm of a positive operator is at most its trace.
>
> ⟨2⟩3. QED. **Proof.** Square Lemma 3(ii) and use $\lambda_{2l-n}^m\lambda_l^{-2m}=e^{-fnm}e^{m(h(2l-n)-2h(l))}$. Since $2l-n\ge l$, $h(2l-n)\le h(l)\le2h(l)$.

⟨1⟩2. (i) holds.

> ⟨2⟩1. The first inequality. **Proof.** ⟨1⟩1, which passes to pointwise limits $l\to\infty$ at fixed $n,m$.
>
> ⟨2⟩2. $B(X,Y)=\omega_{n,m}(X\otimes Y^{\rm r})$ is Hermitian, nonnegative on pairs of positive elements, and $B(X,1)=\operatorname{Tr}(hX)$. **Proof.** For $X,Y\ge0$ the operator $X\otimes Y^{\rm r}$ is positive. Reflection of the block of $2k\le n$ cells gives $(X\otimes Y^{\rm r})^{\rm r}=Y\otimes X^{\rm r}$. By Lemma 2 it conjugates $\operatorname{Tr}_1(T_n^m\,\cdot)$.
>
> ⟨2⟩3. $B(X,X)\le\operatorname{Tr}(h^{1/2}X^*h^{1/2}X)$. **Proof.** Let $s$ be the support of $h$ and $e=1-s$. Then $\omega_{n,m}(e\otimes1)=0$, and $\omega_{n,m}(1\otimes e^{\rm r})=\overline{B(e,1)}=0$. By Cauchy–Schwarz for the state $\omega_{n,m}$, $B(X,Y)=B(sXs,sYs)$. The right side also depends on $sXs$ only. Apply Lemma 4 to $s\operatorname{End}(u^{2k})s$, with unit $s$ and $B(X,s)=B(X,1)$.
>
> ⟨2⟩4. QED. **Proof.** ⟨2⟩1, ⟨2⟩3 for $X=A$, and $\operatorname{Tr}(h^{1/2}Ah^{1/2}A)\le\operatorname{Tr}(hA^2)$ by Cauchy–Schwarz for $h^{1/2}A$ and its adjoint.

⟨1⟩3. (ii) holds. **Proof.** With $e=1-\operatorname{supp}h$, (i) gives $\varphi(e)=0$, so $\operatorname{supp}\rho\le\operatorname{supp}h$. Put $A=h^{-1/2}\rho h^{-1/2}\ge0$ on the support of $h$. Then $\varphi(A)=\operatorname{Tr}(h^{1/2}Ah^{1/2}A)=\mathsf Q:=\operatorname{Tr}\rho h^{-1/2}\rho h^{-1/2}$. The second inequality in (i) reads $\mathsf Q^2\le\hat Z\mathsf Q$, and $\tilde D_2=\log\mathsf Q$. The first inequality of (ii) is Theorems 5 and 7 of the last input.

⟨1⟩4. (iii) holds. **Proof.** The formula is the definition. For $n\in2\mathcal N$, $q_n(n)=\mathcal D^{-1}Q_n(n)\le\mathcal D^{-1}Q_n(n/2)=1+\varepsilon_n$, and $\kappa_n\le\frac23g$.

⟨1⟩5. QED. **Proof.** ⟨1⟩1–4. ∎

**Output TC2 (the other order of limits).** *Let $n$ be a size, $2k\le n$, and $m\ge1$. For even $N\ge4$ let $\varphi^{(mN)}$ be any pointwise limit of the thermal states $\omega_{l,mN}$ as $l\to\infty$. Every pointwise limit of $\varphi^{(mN)}$ as $N\to\infty$ satisfies TC1(i) and (ii).*

⟨1⟩1. $\omega_{l,mN}(A)\le\big(\operatorname{Tr}_1R_l^N/Z_1(l,mN)\big)^{1/N}$ for $A\ge0$, $R_l=T_l^{m/2}AT_l^{m/2}$. **Proof.** $\operatorname{Tr}_1(T_l^{mN}A)=\operatorname{Tr}_1(R_lT_l^{m(N-1)})$. Use Hölder with the exponents $N$ and $\frac N{N-1}$.

⟨1⟩2. With $M=mN$, $\limsup_lZ_1(2l-n,M)^{1/2}/Z_1(l,M)\le\mathcal D^{1/2}\lambda_M^{-n/2}$. **Proof.** $M\ge4$ is even. By (Turn) $Z_1(l,M)=\mathcal D^{-1}\sum_wd_w\operatorname{Tr}T_{w,M}^l$ is asymptotic to $c\lambda_M^l$ with $c\ge1/\mathcal D$. The ratio tends to $c^{-1/2}\lambda_M^{-n/2}$.

⟨1⟩3. QED. **Proof.** By (1) for the array $(T^mA)^N$, ⟨1⟩1 and ⟨1⟩2, $\varphi^{(M)}(A)\le\big[(\operatorname{Tr}_1R'^N)^{1/2}\mathcal D^{1/2}\lambda_M^{-n/2}\big]^{1/N}$ with $R'=T_n^{m/2}(A\otimes A^{\rm r})T_n^{m/2}$. As $N\to\infty$ the right side tends to $\|R'\|_1^{1/2}e^{-fnm/2}$, since $\Lambda_{mN}/N\to fm$. With TC1 ⟨1⟩1 ⟨2⟩2 this is the first inequality of (i). The rest is TC1 ⟨1⟩2–3. ∎

## 4. What the bound says and does not say

- **It is one-sided.** An event that is rare in the thermal state is rare in the vacuum. Nothing here bounds the thermal state by the vacuum.
- **The reference is thermal.** As $\beta\to\infty$ the bound $\beta\kappa_n+\log q_n(\beta n)$ diverges unless $\kappa_n=0$. So it gives no comparison with the ground state of the smaller ring.
- **Under (Floor) the bound stays positive.** $\log\hat Z(n,\beta n)\ge\beta\kappa_n$ because $q_n\ge1$. Under (Floor) of [PR156](../casimir-floor/README.md) this stays away from zero at fixed $\beta$. The bound does not improve on shorter patches.
- **Both orders of limits have the same bound.** They are not shown to give the same states.
- **Uniformity.** For given $n,m$ there is one constant for all $l\ge n$, all punctures that attain the joint top and all patches of at most $\frac n2$ cells. The displayed uniform estimate along $2\mathcal N$ uses (Heat). The numerical constant in (iii) is not claimed at the first size $\nu$ of the orbit.
