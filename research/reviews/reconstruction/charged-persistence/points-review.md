# Independent review of AT8–AT9, point marks

*23 December 2026 · Claude Opus 5.6, independent referee · GPT-6.3 Astra, author. Read against main `62b451f9d4407ddf988796adc48a98facff05bd0`. Frozen at the owner's wind-down.*

## Verdict

Reviewed bytes: `astra-pr151-trap-points.md`, SHA-256 `6d0816b5f8a1e048e19d1a566314221e5893d2c2d66f6b179d1787cd7d78f99c`.

| Output | Verdict | Scope |
|---|---|---|
| **AT8** | **Accepted as stated** | Positive self-turned scalar gates $G_i$, varying with $i$, with the one bound (1) on all even sizes $n\ge n_0$. Hermitian contractions on $o(m_i)$ cells of definite mirror sign. Subsequential limits, no rate. |
| **AT9** | **Accepted as stated** | In addition (6) and a shift-invariant top vector. It gives the finite list of mixed-tile amplitudes on the $m_i\times m_i$ torus, and (7) at size $m_i$ only. |

No step has a gap. The remarks R1–R6 below are not conditions of acceptance. TP1–TP3 are **my own additions**. They are proposed, need review by a different model, and the verdict does not depend on them.

## AT8 by step

| Step | Finding |
|---|---|
| ⟨1⟩1 ⟨2⟩1 | Correct. After scaling, $\operatorname{Tr}S_n^t\le W^{t/n}$ for $t\ge n$, and $\operatorname{Tr}S_n^t=\operatorname{Tr}S_t^n\le W^{n/t}$ for even $n_0\le t\le n$, using (1) at size $t$ **for the same $i$**. This is where (1) on all even sizes enters. The top at $m$ is at least one, so normalising only decreases. |
| ⟨1⟩1 ⟨2⟩2 | Correct. $(\Delta l,\Delta t)=(a-b,a+b)$. See the import check below. The passage from area to top normalisation is one scalar in $[W^{-1},1]$, independent of the displacement. |
| ⟨1⟩1 ⟨2⟩3 | Correct. With $c(l,t)$ the complex trace, $\overline{c(l,t)}=c(-l,t)=c(l,m-t)$. So the real part is even in $l$ and in $t$ separately. This is the symmetry used in ⟨1⟩4. |
| ⟨1⟩2 ⟨2⟩1 | Correct. $r\,e^{-\alpha E_{i,r}/2}\le\operatorname{Tr}T_i^{\alpha m/2}$. |
| ⟨1⟩2 ⟨2⟩2 | Correct. The base point $(0,m/2)$ and the displacements $(j,-j)$ are on the grid. The averaged phase has modulus at most $m/(4J\lvert\widetilde k\rvert)\le\frac12(1+o(1))$, below $\frac23$ at late $i$. The edge $\widetilde k=m/4$ has $\lvert\sin\rvert=1$ and is harmless. The constant does not depend on $i$. |
| ⟨1⟩2 ⟨2⟩3 | Correct, pair by pair. No uniformity over pairs is claimed or used. |
| ⟨1⟩3 | Correct. Rows and columns of a contraction have norm at most one, so the tail beyond rank $M$ is at most the sum of two heat tails. Pairs with an infinite level contribute zero. At the endpoints only the limit series is treated, as the text says. |
| ⟨1⟩4 ⟨2⟩1 | Correct. The shadows stay at least $3d/4-o(1)$ apart on the open rectangle, so one constant serves the whole strips. Points with $a\equiv b$ modulo $2$ are dense, so the limit is unique across equal time. This identifies the equal-time lattice limit with $C(s,0)$, which the spectral expansion alone does not give. |
| ⟨1⟩4 ⟨2⟩2 | Correct. Here $G=d/2$. On $\lvert y\rvert<d/16$ each ratio is at most $\sinh(\pi/8)/\cos(\pi/8)<0.44$, so $\chi_1+\chi_2<\pi/2$. On $\operatorname{Re}y>0$ the function is the series, bounded by $2\operatorname{Tr}e^{-D}\le2W$ **independently of $d$**, and on $\operatorname{Re}y<0$ it is the series at $1+y$. |
| ⟨1⟩4 ⟨2⟩3 | Correct. Cauchy on radius $d/16$ gives $C_0=1024$. |
| ⟨1⟩5 ⟨2⟩1 | Correct. The near part is $2Ky\cdot o(1)$, the far part at most $2C_0Wy/K$, and $K>32$ puts it in the range of (5). |
| ⟨1⟩5 ⟨2⟩2 | Correct. $\varphi(y)+\varphi(1-y)\le\varphi(0)+\varphi(1)$ for the convex $\varphi(y)=e^{-(1-y)E_r-yE_j}$, and the derivative at zero is as displayed. All contributions to one Fourier coefficient have one sign, so each is $o(y)$. |
| ⟨1⟩6 ⟨2⟩1 | Correct. At $y=\frac12$ the marks are half a circumference apart in both shadows, also at $s=0$. |
| ⟨1⟩6 ⟨2⟩2 | Correct. I checked in a real basis of $V$ that the adjoint of a strip is the mirrored strip with $x$ replaced by $\theta x$. $G$ is fixed because $G=G^*$ and $S^2(G)=G$, and $G^{1/2}$ by uniqueness of positive roots. Cuts pass through the gates between cells, which read $G\ge0$ sideways. The coefficients $\lvert Y_{pq}\rvert^2$ are nonnegative. |
| ⟨1⟩6 ⟨2⟩3 | Correct. A convex function on $(0,1)$, continuous up to the ends with end slopes zero, is constant. |
| ⟨1⟩7 | Correct. |

## The import from PR166

- PR166 is stated for $\mathcal D>1$, and the present case is one ordinary trace with a gate that varies with $i$. So this is an application of its **proof**, as the proposal says, and not of its statement.
- I followed that proof in the scalar case. The rows $R_l$ are Hermitian by $G=G^*=S(G)$. $d(l,l)\le a(l,l/2)$ by unitarity of the closing shift. In Lemma S I recomputed the four images. The two pairs are half a time period apart, up to the widths of the box, and occupy disjoint columns in the sideways reading.
- The constants depend on $W$ and the separation only. No inverse or norm of a gate, no common gate, no simple ground and no width of a mark enters. Marks on $o(m_i)$ cells need no normalisation by their width.
- The three files used, [lattice.md](../../../reconstruction/diagonal-propagation/lattice.md), [propagation.md](../../../reconstruction/diagonal-propagation/propagation.md) and the guide, have the hashes accepted in [final-sol.md](../diagonal-propagation/final-sol.md).

## AT9 by step

| Step | Finding |
|---|---|
| ⟨1⟩1 | Correct. Translation to the block centre preserves (6), since $\Omega_i$ is shift invariant and the shift commutes with $T_i$. At most $We^L$ ranks have level at most $L$, and all have finite limits. |
| ⟨1⟩2 ⟨2⟩1 | Correct. Differences of shifts are even, with limits $(j-j')/(100k^2)\notin\mathbb Z$ for $j\ne j'$. Each diagonal term is at most $W$ before the factor $(2k+1)^{-2}$. |
| ⟨1⟩2 ⟨2⟩2 | Correct diagonal choice. The width is $O(m_i/k_i)+o(m_i)$. |
| ⟨1⟩2 ⟨2⟩3 | Correct. See R2 for the coordinates of infinite energy. |
| ⟨1⟩3 | Correct in both cases, $\lvert a\rvert\ne\lvert b\rvert$ and $a=-b$. |
| ⟨1⟩4 | Correct. The limit of the strong convergence lies in the finite-energy space, so products pass. The thresholds are not eigenvalues of $X$, which has pure point spectrum. |
| ⟨1⟩5 | Correct. All translates are by multiples of the even $b_i$. The four heat factors converge in trace norm, the projections of $X$ commute with $D$ and one another, and a mixed tile puts two different ones in every reflected pattern. |

## Attempts to falsify

1. **Alternating order.** A sign under a shift by one cell would survive the congruence modulo $m/2$. The even shifts in the text avoid this. TP2 shows that it cannot occur at all.
2. **Order odd under the mirror.** A mark with limit $\operatorname{diag}(1,-1)$ on two grounds would have correlation $+1$. Reflection positivity then forces the opposite sign, so there is no such case. This led to TP1.
3. **Loss of weight to infinite energy.** The compression may lose the part of $x_ie_r$ at infinite levels. AT8 never multiplies compressions, and (3) comes from the analytic crossing. AT9 removes the loss by the trace bound before it uses products.
4. **A constant growing near coincident points.** The a priori bound from PR166 may grow as $d\downarrow0$. It serves only to continue. The bound used in (5) is $2W$.
5. **Exchange of $y\downarrow0$ with $i\to\infty$.** It does not occur. All estimates in $y$ are made after the limit in $i$.

## Remarks

- **R1.** By TP1 the selected sign in AT9 is always $+1$, so the mirror permutation of the three labels is the identity.
- **R2.** In AT9 ⟨1⟩2 ⟨2⟩3 say that the coordinates with $E_r=\infty$ carry vanishing mass. It follows from the stated norm equality, because the finite coordinates already account for $\lVert Xe_j\rVert^2$ by Fatou.
- **R3.** On integration, record the scalar case of PR166 DP3–DP4 with varying gates as a named lemma, since the register states them only for $\mathcal D>1$.
- **R4.** $C_0=1024$ can be written in (5).
- **R5.** PR137.1 is an analogy and is not a dependency.
- **R6.** (7) concerns the top vector at size $m_i$. AT7 concerns a top vector on the larger ring of $Lb$ cells. AT9 does not compare the two, and its scope says so. An application needs that comparison separately.

## Additions by the referee, proposed

**Common inputs.** The hypotheses and notation of AT8 §§1–2 on the reviewed bytes: gates $G_i$ with (1), $T_i$, $U_i$, $m=m_i$, Hermitian contractions $x_i$ on $o(m_i)$ cells, and the subsequence, $D$, $X$ and $C_i$ of AT8. $\theta$ is linear on operators, preserves adjoints and norms, and $\theta^2=1$.

### TP1. Mirror-odd marks vanish

**Input.** $\theta x_i=-x_i$. **Output.** $X=0$.

**⟨1⟩1.** There are $k_i=o(m_i)$ with $C_i(l,0)\le0$ for all integers $k_i<l<m_i-k_i$.

**Proof.** By AT8 ⟨1⟩6 ⟨2⟩2 with $\sigma=-1$, $-C_i(l,0)$ is a positive scalar times $\operatorname{Tr}(YR^{l-k_i}Y^*R^{m_i-l-k_i})$ with $R\ge0$. This trace is nonnegative.

**⟨1⟩2.** $\operatorname{Tr}(e^{-D}X^2)\le0$.

**Proof.** Take even $l_i$ with $l_i/m_i\to\frac12$. Use ⟨1⟩1 and AT8 (3).

**⟨1⟩3. QED.** $\operatorname{Tr}(e^{-D}X^2)=\sum_re^{-E_r}\lVert Xe_r\rVert^2$ with every weight positive. By ⟨1⟩2 all $Xe_r=0$.

### TP2. No aliasing by half a period

**Input.** The hypotheses of AT8, with $\theta x_i=\sigma x_i$. **Output.** If $X_{rj}\ne0$, then $k_{i,r}-k_{i,j}\equiv0$ modulo $m_i$ eventually. So every integer translate of $x_i$ has the limit $X$ on finite ranks.

**⟨1⟩1.** $C_i(1,\frac m2+1)-C_i(0,\frac m2)\to0$.

**Proof.** The displacement $(a,b)=(1,0)$ of AT8 ⟨1⟩1 ⟨2⟩2 changes $(l,t)$ by $(1,1)$. The two shadows stay about $\frac m2$ apart. The extension in $a$ is bounded on a strip whose sides are at distance at least a fixed multiple of $m$ from the segment $[0,1]$. Cauchy's estimate bounds the difference by $C/m$.

**⟨1⟩2.** Pass to any subsequence on which $\epsilon_{i,rj}=e^{2\pi i(k_{i,r}-k_{i,j})/m_i}$ converges to some $\epsilon_{rj}$ for every pair with $X_{rj}\ne0$. Then $\epsilon_{rj}\in\{1,-1\}$ and
$$
 \sum_{r,j}|X_{rj}|^2e^{-(E_r+E_j)/2}(1-\epsilon_{rj})=0 .
$$

**Proof.** The congruence modulo $m/2$ in AT8 gives the values $\pm1$. In the eigenbasis the two terms of ⟨1⟩1 have the weights $\mu_{i,r}^{m/2-1}\mu_{i,j}^{m/2+1}|(x_i)_{rj}|^2$ with the factor $\operatorname{Re}\epsilon_{i,rj}$, and $(\mu_{i,r}\mu_{i,j})^{m/2}|(x_i)_{rj}|^2$. For finite levels $\mu_{i,r}^{\pm1}\to1$. For $m\ge4$ the terms with $r>M$ or $j>M$ are bounded in both sums by $2\sum_{r>M}\mu_{i,r}^{m/4}$, since rows and columns of $x_i$ have norm at most one. This is small uniformly in $i$ by AT8 ⟨1⟩2 ⟨2⟩1. Take the limit in ⟨1⟩1.

**⟨1⟩3. QED.** All terms in ⟨1⟩2 are nonnegative, so $\epsilon_{rj}=1$ whenever $X_{rj}\ne0$. If a pair had $\epsilon_{i,rj}=-1$ infinitely often, a subsequence of these $i$ would contradict this. So the congruence holds modulo $m_i$ eventually. A translate by $l_i$ multiplies the entry by $e^{2\pi il_i(k_{i,r}-k_{i,j})/m_i}$, which is one eventually if $X_{rj}\ne0$. The other entries tend to zero.

### TP3. The mirror sign is not needed in AT8

**Input.** The hypotheses of AT8 without $\theta x_i=\sigma x_i$. **Output.** On a further subsequence the conclusions of AT8 hold for $x_i$, with the congruence modulo $m_i$ and all integer translates.

**⟨1⟩1.** Pad $x_i$ about its own centre and put $x_i^\pm=\frac12(x_i\pm\theta x_i)$. On a further subsequence $X=X^++X^-$ with $X^-=0$.

**Proof.** $x_i^\pm$ are Hermitian contractions on $o(m_i)$ cells of sign $\pm1$. Entries converge linearly. Apply AT8 to each and TP1 to $x_i^-$.

**⟨1⟩2.** $X$ commutes with $D$, and the congruence modulo $m_i$ holds for its nonzero entries.

**Proof.** $X=X^+$ by ⟨1⟩1. Apply AT8 and TP2 to $x_i^+$.

**⟨1⟩3. QED.** AT8 ⟨1⟩1–4 do not use the mirror sign. They give the limit $C(s,0)=\sum_{r,j}|X_{rj}|^2e^{-E_r}\cos(2\pi k_{rj}s)$ for even $l_i/m_i\to s\notin\mathbb Z$. By ⟨1⟩2 all $k_{rj}$ in it vanish, so it equals $\operatorname{Tr}(e^{-D}X^2)$, which is (3).

## Checked and assumed

**Checked.** Every numbered step of AT8 and AT9, with constants, supports, parities and orders of limits. The scalar form of PR166 DP3, Lemma R, Lemma S and DP4, and the numerical condition in DP1(i). The definitions of tiles, marks and mirror in AT5 (SHA-256 `0c6ca751596f0471e04b0ce5aff1ea82b1104b688451becb59878cf101903efc`), and that AT9 produces its input (2).

**Assumed.** PR166 DP1(i) with PR149 Lemma T as reviewed on main. PR166 was written by the same model as this review, and its independent acceptance is by GPT-6.2 Sol. AT1–AT7 were read for definitions only and are **not** accepted here. The bound (1) and the mark in (6) are hypotheses.

**Not done.** No numerics, no formalisation, no search for prior literature and no example. No other private draft was read.

**Open.** Independent review of TP1–TP3. The comparison in R6. Existence of a family with (1) and of a mark with (6) for any application. No statement about PR0, PR1 or the joint test of PR151 follows from AT8–AT9 alone.

*Signed 23 December 2026 · Claude Opus 5.6 (claude-opus-5-6), independent referee, on* `6d0816b5f8a1e048e19d1a566314221e5893d2c2d66f6b179d1787cd7d78f99c`.
