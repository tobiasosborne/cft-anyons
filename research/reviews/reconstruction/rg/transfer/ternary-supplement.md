# Supplements to the ternary transfer (T1–T5)

22 December 2026. Written by **Claude Opus 5.6** with the [report on PR129](ternary.md). The study is [scale.md](../../../../reconstruction/rg/scale.md), SHA-256 `30b8080621a20f8b323aaae78f7aed271f0b51747d4234b92ed5b8e3d1e85f8e`. It is not edited here.

**Status of every item. Proposed, awaiting a fresh check.** The check must come from a different model.

| Item | Purpose | Uses (H) |
|---|---|---|
| T1 | Mixed Schatten exponents in S3, S6, S7, S8 | no |
| T2 | A24 §5 on the retained strips of S4 ⟨1⟩6 | no |
| T3 | (S3) line 3 in one puncture | no |
| T4 | Marked heat products, exact scope | yes |
| T5 | The rows used by SC2 §2 step 2 | yes, for the trace |

Notation is that of S2. $Z_{z,m}(s)=\operatorname{Tr}_{K_{z,m}}e^{-sD_m}$, $Z_m=\sum_zZ_{z,m}$ with one copy per simple puncture, and $\|\cdot\|_p$ is the ordinary Schatten norm.

## T1. Hölder with mixed exponents

*Proposed, awaiting a fresh check.*

**Inputs.** Finite complex matrices $X_1,\dots,X_k$ whose product is defined. Exponents $r_a\in[1,\infty]$ and $r\in(0,\infty]$ with $\sum_a1/r_a=1/r$.

**Output.** $\|X_1\cdots X_k\|_r\le\prod_a\|X_a\|_{r_a}$, where $\|X\|_r=(\sum_is_i(X)^r)^{1/r}$ also for $r<1$.

**⟨1⟩1.** One may take all matrices square and invertible.

**Proof.** Extend each by zero to a common direct sum of the spaces. This changes no positive singular value. Both sides are continuous in the entries, and invertible matrices are dense.

**⟨1⟩2.** For the decreasing singular values and every $l$, $\prod_{i\le l}s_i(X_1\cdots X_k)\le\prod_{i\le l}\prod_as_i(X_a)$.

**Proof.** The left side is the norm of the $l$th exterior power of the product. This norm is submultiplicative.

**⟨1⟩3.** For $0<r<\infty$, $\sum_is_i(X_1\cdots X_k)^r\le\sum_i\prod_as_i(X_a)^r$.

**Proof.** Put $\alpha_i=\log s_i(X_1\cdots X_k)$ and $\beta_i=\sum_a\log s_i(X_a)$, both decreasing. By ⟨1⟩2 the partial sums of $\alpha$ are at most those of $\beta$. Hence $\sum_i(\alpha_i-t)_+\le\sum_i(\beta_i-t)_+$ for each real $t$, as in R38 §1 step 1. Multiply by $r^2e^{rt}$ and integrate over $t\in\mathbb R$. Since $r^2\int(x-t)_+e^{rt}dt=e^{rx}$, this is the claim.

**⟨1⟩QED.** The output holds.

**Proof.** If $r=\infty$ all $r_a=\infty$ and the norm is submultiplicative. Otherwise apply the scalar Hölder inequality with exponents $r_a/r$ to the right side of ⟨1⟩3 and take $r$th roots.

## T2. Sideways positivity on a retained strip

*Proposed, awaiting a fresh check.*

**Inputs.**

* A nonzero object $X$ of $\mathcal C$ with a standard solution $R_X:1\to X\bar X$, $\bar R_X:1\to\bar XX$ as in A24 §1. No factorisation of $X$ into letters is assumed.
* $S_X:\operatorname{End}(\bar XX)\to\operatorname{End}(X\bar X)$ by the formula of A24 §1. $p_0=R_XR_X^*/d_X$, $Q=1-p_0$.
* For (b), the compressed homogeneous strip of S4. The half strip $X$ is the ordered product of the retained blocks on one side of a block cut. $W$ is the corresponding original word in the letters $u$. $v:X\to W$ is the product of the retained inclusions, and $\bar v:=(v^\vee)^*:\bar X\to\bar W$ is the mirrored inclusion. By S4 ⟨1⟩1 this is the product inclusion on the mirrored blocks. The strip operator is $H=a\otimes1+1\otimes b+g$ with $b=b^*$ the compressed open Hamiltonian on $X$, $a=b^\vee$ on $\bar X$, and $g=-(\bar v\otimes v)^*(1\otimes A\otimes1)(\bar v\otimes v)$ the compressed original edge at the cut.
* (R) of PR10 §1, in particular $S_u(A)\ge0$.

**Output.**

(a) If $H=H^*\in\operatorname{End}(\bar XX)$, $K=S_X(-H)=K^*$ and $QKQ\ge0$, then $S_X(e^{-tH})\ge0$ for every $t\ge0$.

(b) The compressed strip satisfies the hypotheses of (a). Adding a real scalar to $H$ changes nothing.

**⟨1⟩1.** $S_X$ is a linear bijection, $S_X(1)=d_Xp_0$, and $S_X(TU)=M(S_X(U)\otimes S_X(T))M^*$ with $M=1_X\otimes\bar R_X^*\otimes1_{\bar X}$.

**Proof.** A24.1 steps 1–2 and A24.5 step 1 use only interchange and the two zigzag identities of $(R_X,\bar R_X)$. The projections $p_r$ with $r\ge1$ do not occur there.

**⟨1⟩2.** Output (a) holds.

> **⟨2⟩1.** For $L=(QKp_0+\frac12p_0Kp_0)/d_X$ and $s\ge0$ put $F_s=(1+sL)d_Xp_0(1+sL)^*+sQKQ$. Then $F_s\ge0$ and $F_s=d_Xp_0+sK+O(s^2)$.
>
> **Proof.** Both summands are positive. The linear term is $QKp_0+p_0KQ+p_0Kp_0+QKQ=K$ by $K=K^*$.
>
> **⟨2⟩2.** $Z_N=S_X^{-1}(F_{t/N})$ satisfies $Z_N^N\to e^{-tH}$ at fixed $t$.
>
> **Proof.** By ⟨1⟩1 and ⟨2⟩1, $Z_N=1-tH/N+O_t(N^{-2})$ in finite dimension. Telescope against $e^{-tH/N}$.
>
> **⟨2⟩QED.** $S_X(Z_N^N)\ge0$ by induction with ⟨1⟩1, since tensor products and compression by $M$ preserve positivity. Take the limit.

**⟨1⟩3.** For $T\in\operatorname{End}(\bar WW)$, $S_X((\bar v\otimes v)^*T(\bar v\otimes v))=(v\otimes\bar v)^*S_W(T)(v\otimes\bar v)$.

**Proof.** Use $R_X=(v^*\otimes\bar v^*)R_W$, a standard solution by S4 ⟨1⟩1. By (T), $(vv^*)^\vee=\bar v\bar v^*$ slides across the cup. So $(1_X\otimes\bar v)R_X=(v^*\otimes1)R_W$ and $R_X^*(v^*\otimes1)=R_W^*(1\otimes\bar v)$. Insert both in the formula for $S_X$. The first removes $\bar v$ at the input of $T$ and leaves $v^*$ on the first output leg. The second removes $v^*$ at the output of $T$ and leaves $\bar v$ on the last input leg. The remaining $v$ and $\bar v^*$ act on the free legs.

**⟨1⟩4.** $S_X(-g)\ge0$.

**Proof.** $W$ is a word in the self-dual letter $u$. The padding formula of A24.1 gives $S_W(1\otimes A\otimes1)=d_BJ_1S_u(A)J_1^*$ with $W=uB$. This is positive by (R). Apply ⟨1⟩3.

**⟨1⟩5.** $S_X(a\otimes1)+S_X(1\otimes b)$ is self-adjoint and its $Q,Q$ block is zero.

**Proof.** The defining formula gives $S_X(a\otimes1)=(1_X\otimes a)R_XR_X^*$ and $S_X(1\otimes b)=R_XR_X^*(b\otimes1_{\bar X})$. By (T) with $a=b^\vee$, $(1_X\otimes a)R_X=(b\otimes1_{\bar X})R_X$. Since $b=b^*$ the two terms are adjoint to each other. Use $QR_X=0$.

**⟨1⟩QED.** Both outputs hold.

**Proof.** (a) is ⟨1⟩2. For (b), $K=S_X(-H)$ is self-adjoint by ⟨1⟩4–5 and $QKQ=QS_X(-g)Q\ge0$. A scalar transforms to a multiple of $p_0$.

## T3. The Schatten bound in one puncture

*Proposed, awaiting a fresh check.*

**Inputs.** S2 without (H) and (G). (S12) at levels below $j$, the slot estimates S3 ⟨1⟩1 and ⟨1⟩4, and the factorisation S6 ⟨1⟩2 / ⟨2⟩1. An allowed list at level $j$ of total $m$, and a simple puncture $z$ with $K_{z,m}\ne0$. $T_{j,z}$ is the block of the normalised row on that puncture. $\tau_j=t_j/m$.

**Output.** There is $u_j\ge0$, $u_j=O(n^{-P-1})$, uniform in list, level and puncture, with
$$\|T_{j,z}\|_p\le e^{u_j}\max\{1,Z_{z,m}(p\tau_j)^{1/p}\}\qquad(1\le p\le\infty).$$
At $p=\infty$ the maximum is one. For $z=1$ the maximum equals $Z_{1,m}(p\tau_j)^{1/p}$.

**⟨1⟩1.** At level zero $\|T_{0,z}\|_p\le e^{u_0}Z_{z,m}(p\tau_0)^{1/p}$ with $u_0=O(n^{-P-2})$, read as the largest heat eigenvalue at $p=\infty$.

**Proof.** The slot matrix, its marked versions and its square roots are block diagonal over the punctures. The logarithm estimate, min–max, Cauchy extraction and Hölder (T1) of S3 apply on each block with the same constants.

**⟨1⟩2.** Put $N_i(p)=\max\{1,Z_{z,m}(p\tau_i)^{1/p}\}$. Then $N_i(3p)^3=N_{i+1}(p)$.

**Proof.** $\tau_{i+1}=3\tau_i$, so $Z_{z,m}(3p\tau_i)^{3/(3p)}=Z_{z,m}(p\tau_{i+1})^{1/p}$. Cubing preserves the maximum with one. At $p=\infty$ both sides are one.

**⟨1⟩3.** If $\|T_{i,z}\|_q\le e^{u_i}N_i(q)$ for all $1\le q\le\infty$, the same holds at level $i+1$ with $u_{i+1}=3u_i+2n^{-P-2}$.

**Proof.** The transition has at least twelve old columns. (S12) gives $\|\widehat T_{i,z}-T_{i,z}\|_{3p}\le n^{-P-2}$ since $3p\ge2$ and a block has smaller Hilbert–Schmidt norm than the sum. As $N_i(3p)\ge1$, $\|\widehat T_{i,z}\|_{3p}\le e^{u_i+n^{-P-2}}N_i(3p)$. Apply T1 to $I^*\widehat T_{i,z}T_{i,z}\widehat T_{i,z}I$ and then ⟨1⟩2.

**⟨1⟩QED.** The output holds.

**Proof.** ⟨1⟩1 starts the induction and ⟨1⟩3 continues it. The solution is $u_j+n^{-P-2}=3^j(u_0+n^{-P-2})$ and $3^j\le n$. For $z=1$ the ground of PR10 T-A gives $Z_{1,m}\ge1$.

**Scope.** For $z\ne1$ with $Z_{z,m}(p\tau_j)<1$ the bound is absolute. A relative bound there is not proved. The canonical generator satisfies $\operatorname{Tr}_ze^{-\beta D'}\le Z_{z,m}(\beta)$ in every puncture by min–max.

## T4. Marked heat products

*Proposed, awaiting a fresh check.*

**Inputs.** S2 with (H). A fixed integer $k\ge1$ and a compact interval $J_0\subset(0,\infty)$. Rings $m\le n$ with $m$ comparable to $n$. Numbers $\beta_0,\dots,\beta_k\in J_0$ with $\beta_i\ge\tau$. Operators $M_1,\dots,M_k$ on the joint space $K_m$ with $\|M_i\|\le1$. For each $i$ let $\mathsf C_i$ be $T^{\beta_i/\tau}$ or $e^{-\beta_iD'}$ on the retained space. Put $F_i=e^{-\beta_iD_m}$ and $M_i'=S^*M_iS$.

**Output.** With a constant depending on $k,J_0,P,h,q_0,J,\mathcal C$, the bound in (H) and the ratio $n/m$ only,
$$\big\|S\,\mathsf C_0M_1'\mathsf C_1\cdots M_k'\mathsf C_k\,S^*-F_0M_1F_1\cdots M_kF_k\big\|_1\le C\,n^{(4-P)/4}.$$
The same bound holds for the difference of the closed traces $\operatorname{Tr}(M_1'\mathsf C_1\cdots M_k'\mathsf C_k)$ and $\operatorname{Tr}(M_1F_1\cdots M_kF_k)$. For $P_S\ne1$ no such bound holds for all norm-one marks if $\mathsf C_0$ and $F_0$ are omitted from the first display.

**⟨1⟩1.** Put $C_i=S\mathsf C_iS^*$. Then $S\,\mathsf C_0M_1'\cdots M_k'\mathsf C_k\,S^*=C_0M_1C_1\cdots M_kC_k$.

**Proof.** Insert $S^*S=1$ next to each $M_i'$. This gives $P_SM_iP_S$ between lifted factors, and $C_iP_S=P_SC_i=C_i$. Every mark has a lifted factor on both sides.

**⟨1⟩2.** $\|C_i-F_i\|_1\le C'n^{(4-P)/4}$ and $\|C_i\|\le1+C'n^{3-P}$, $\|F_i\|\le1$.

**Proof.** The first is (S15). The second is (S3) line 3 at $p=\infty$ raised to the power $\beta_i/\tau\le C''n$, or $D'\ge0$.

**⟨1⟩3.** The first display holds.

**Proof.** Replace the factors $C_i$ by $F_i$ one at a time. Each of the $k+1$ differences has one factor bounded in trace norm by ⟨1⟩2. The other factors are bounded in operator norm.

**⟨1⟩4.** The closed traces satisfy the same bound.

**Proof.** By cyclicity $\operatorname{Tr}(M_1'\mathsf C_1\cdots M_k'\mathsf C_k)=\operatorname{Tr}(M_1C_1\cdots M_kC_k)$, since every mark again has a lifted factor on both sides around the trace. Telescope as in ⟨1⟩3.

**⟨1⟩5.** The factor on the left cannot be omitted.

**Proof.** Take $k=1$, $\zeta_0$ the unit ground, $\zeta$ a unit vector with $P_S\zeta=0$ and $M_1=|\zeta\rangle\langle\zeta_0|$. Then $SM_1'\mathsf C_1S^*=P_SM_1C_1=0$, whereas $\|M_1F_1\|=\|\langle\zeta_0|F_1\|=1$.

**⟨1⟩QED.** Steps ⟨1⟩3–5 prove the output.

**Scope.** ⟨1⟩5 uses an arbitrary global mark. A mark at an exposed end can be treated by the output test of S8 ⟨1⟩5. The estimate is absolute and joint. It says nothing about spatial marks inside (S17).

## T5. The rows at level $\sqrt n$ on two rings

*Proposed, awaiting a fresh check.* This isolates what [SC2 §2 step 2](../../../../reconstruction/rg/synthesis-check.md) takes from S2. It is not a review of SC2.

**Inputs.**

* PR10 (R), fixed $P\ge20$, $h>0$, and $q_0,K_0$ as in S2 and S4. (H). Not (G).
* $q\in\{2,3\}$, $n$ even, $m=qn$. One run of S2 with **upper working size $m$**, so $w=K_0\log^2m$.
* $j$ with $q_j\in[\sqrt n,3\sqrt n)$. Even widths $x_i\in[2q_j,3q_j]$ with $\sum x_i=n$.
* For $r=n$ the level-$j$ list $(x_i)$. For $r=m$ the level-$(j+1)$ list $(qx_i)$. $T_r$ is the row on the retained **unit** space, $S_r$ the product placement, $\tau_n=t_j/n$, $\tau_m=t_{j+1}/m$.
* Fixed $b>0$ and $k_r$ a nearest integer to $b/(2\tau_r)$. $G_r=e^{-bD_{1,r}/2}$.

**Output.** For all large $n$ both lists are allowed. $T_r\ge0$, $T_r^{k_r}\ne0$, and
$$\|S_rT_r^{k_r}S_r^*-G_r\|_2=O_b(n^{-1/2}),\qquad
\left\|\frac{S_rT_r^{k_r}S_r^*}{\|T_r^{k_r}\|_2}-\frac{G_r}{\|G_r\|_2}\right\|_2=O_b(n^{-1/2}).$$
The constant depends on $b,h,P,q_0,J,\mathcal C$ and the bound in (H).

**⟨1⟩1.** The lists are allowed and $\tau_r\asymp n^{-1/2}$.

**Proof.** $x_i\in I_j$. For $q=2$, $qx_i\in[4q_j,6q_j]$, and for $q=3$, $qx_i\in[6q_j,9q_j]$. Both lie in $I_{j+1}=[3q_j,9q_j]$. The number of blocks is at least $n/(3q_j)\ge\sqrt n/9$, eventually at least four. $4q_{j+1}=12q_j<36\sqrt n\le m$ eventually, so $j+1\le b(m)$. The totals $n$ and $m$ are at most the upper size. Finally $t_i=hq_i/q_0$.

**⟨1⟩2.** For $B_r=S_rT_rS_r^*$, $\|B_r-e^{-\tau_rD_{1,r}}\|\le C m^{2-P}$.

**Proof.** (S3) line 2 holds in the unit puncture. The high blocks of the comparison and of the heat are positive and at most $e^{-\tau_r\Lambda_r}$. Here $\tau_r\Lambda_r=t\,w/8$ with $t\ge h\sqrt n/q_0$. This is smaller than every inverse power.

**⟨1⟩3.** $\|B_r^{k_r}-e^{-k_r\tau_rD_{1,r}}\|=O_b(m^{5/2-P})$.

**Proof.** $k_r=O_b(\sqrt n)$. The norms of $B_r$ are at most $e^{O(m^{2-P})}$ by (S3) line 3 at $p=\infty$. Telescope ⟨1⟩2.

**⟨1⟩4.** The trace norms of the two powers in ⟨1⟩3 are $O_b(1)$.

**Proof.** (S3) line 3 on the unit puncture, or T3 with $z=1$, at $p=k_r\ge1$ gives $\operatorname{Tr}B_r^{k_r}\le e^{O(m^{5/2-P})}Z_{1,r}(k_r\tau_r)$. Eventually $k_r\tau_r\ge b/4$. (H) and the heat bound of §1 ⟨1⟩3 / ⟨2⟩1 of the study bound $Z_{1,r}(b/4)$. This is the first use of (H).

**⟨1⟩5.** $\|B_r^{k_r}-e^{-k_r\tau_rD_{1,r}}\|_2=O_b(m^{(5/2-P)/2})$.

**Proof.** $\|X\|_2^2\le\|X\|\,\|X\|_1$ with ⟨1⟩3–4.

**⟨1⟩6.** $\|e^{-k_r\tau_rD_{1,r}}-G_r\|_2=O_b(n^{-1/2})$.

**Proof.** $|k_r\tau_r-b/2|\le\tau_r/2$ and both exponents are at least $b/4$ eventually. For $E\ge0$ the scalar difference is at most $\frac{\tau_r}2Ee^{-bE/4}\le\frac{4\tau_r}{eb}e^{-bE/8}$. Its Hilbert–Schmidt sum is at most $\frac{4\tau_r}{eb}Z_{1,r}(b/4)^{1/2}$. Use (H) and ⟨1⟩1.

**⟨1⟩QED.** The output holds.

**Proof.** S2 part 1 gives $T_r\ge0$. Steps ⟨1⟩5–6 give the first estimate, since $(5/2-P)/2<-1/2$. $\|G_r\|_2\ge1$ because the ground lies in the unit puncture. Hence $T_r^{k_r}\ne0$ eventually. For $G\ne0$, $X\ne0$, $\|X/\|X\|_2-G/\|G\|_2\|_2\le2\|X-G\|_2/\|G\|_2$.

**Order of limits and scope.** $P,h,b,q_0$ are fixed first, then $n\to\infty$. The estimate is uniform over the admissible width lists and over $q\in\{2,3\}$. (G) is not used. (H) is used only in ⟨1⟩4 and ⟨1⟩6. The same proof on the joint list replaces $Z_{1,r}$ by $Z_r$. No relation between the retained spaces of the two rings is claimed.
