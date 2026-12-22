# What does an exact return on all rings cost in rank?

*22 December 2026. PR155 (PR155.0–PR155.3), by Claude Opus 5.6. [First review](../../reviews/reconstruction/finite-return-rank/review-sol.md) by GPT-6.2 Sol, and [all reports](../../reviews/reconstruction/finite-return-rank/). Repaired after the first review: PR155.0 ⟨1⟩2–3 with the referee's addition R1, and the scope statements listed there as W1–W2 and P1–P7. The wording was then repaired as in S1–S5 of the [recheck](../../reviews/reconstruction/finite-return-rank/recheck-sol.md). The status is recorded in the [claim register](../../README.md).*

**Question.** A Wilsonian step glues $b\times b$ cells of a torus and returns to the old units. Suppose the closed amplitudes return exactly on all rings, up to one bulk scalar. How many states must the returned transfer have, counted in both directions of the torus? Can errors that tend to zero avoid this cost?

**Answer.** An exact return preserves the forward rank and the turned weighted rank of the blocked complete power-trace presentations. In one direction the amplitude is the trace of all powers of one positive operator, in the other a weighted sum of such traces. The numbers alone fix the nonzero spectrum in the first direction and the weighted spectrum in the second. If the ground energy of the original ring has a finite-size term, the turned rank grows at least exponentially in the block length $b$.

Suppose instead that each of the two ranks at reference size one has lower exponential growth rate zero in the block length. Then the finite-size term vanishes exactly, and the closed amplitude, without its bulk scalar, decreases to a positive integer. Under fixed rank bounds at every size, return errors that tend to zero in each shape force every finite-size energy to zero, and every normalised subsequential limit starts an exact orbit of this kind. So an initial finite-size energy of absolute value above a fixed threshold, at one of finitely many given sizes, implies an error floor within a fixed finite number of steps.

**The mechanism.** Read the same torus in both directions. In the direct reading the difference between the logarithm of the amplitude and $M\ell(N)$ lies between $0$ and $\log r_N$. In the turned reading the difference from $N\ell'(M)$ lies between $-\log\mathcal D$ and $\log r'_M$. With slowly growing ranks the two leading exponents can agree on arbitrarily large tori only if both are proportional to the area.

| Output | Statement | Hypotheses |
|---|---|---|
| PR155.0 | The unit amplitude either vanishes identically or has a complete two-way presentation of finite rank | Any unitary fusion category and nonzero strand, with faces positive in both readings |
| PR155.1 | The ranks are determined by the amplitude. A finite-size energy costs an exponential rank. For positive definite faces on a strand with $d_u>1$, an exact return by $b$ to faces on a strand $v$ needs $d_v\ge d_u^{\,b}$ | complete presentation, and face hypotheses for the last sentence |
| PR155.2 | Both leading exponents are exactly linear, and the normalised amplitude decreases to an integer. $\operatorname{Tr}T_1/\lVert T_1\rVert$ decreases strictly at each step unless the normalised amplitude is already one constant integer | complete presentations, exact returns by one factor at every step, lower exponential growth rate zero for both ranks |
| PR155.3 | Errors tending to zero force every finite-size energy to zero. Normalised subsequential limits start exact orbits. An initial finite-size energy of absolute value above a threshold forces an error floor over finitely many steps | fixed rank bounds at every size, fixed weights |

**Scope in one sentence.** The hypotheses count the nonzero levels of the **complete** transfer, whose powers give the closed amplitude at all sizes. They do not count the variables that a step chooses to retain. [§6](#6-what-does-not-follow) lists what does not follow. In particular nothing here obstructs [PR0](../principle.md#6-the-direct-reconstruction-conjecture).

## 1. Complete two-way presentations

**Data.** $\mathcal C$ is a unitary fusion category with the conventions of [A1 §1](../../annulus-lattice.md#1-setting), $\mathcal D=\sum_{i\in\operatorname{Irr}\mathcal C}d_i^2$, and $w$ runs over the simple objects of $Z(\mathcal C)$ with $d_w=d_{Fw}\ge1$. Sizes $N,M$ run over $\mathbb N=\{1,2,\dots\}$. All operators act on complex Hilbert spaces, and $\operatorname{Tr}$ is the ordinary trace.

**Definition (record).** A *record* is a function $f:\mathbb N^2\to(0,\infty)$ for which there are positive operators $T_N$ and $T'_{w,M}$, each of finite rank, with
$$
 f(N,M)=\operatorname{Tr}T_N^{\,M}=\mathcal D^{-1}\sum_wd_w\operatorname{Tr}\big(T'_{w,M}\big)^N
 \qquad\text{for all }N,M\ge1 .                                                                               \tag{1}
$$
Both equalities are required for **all** powers. $T_N$ does not depend on $M$, and $T'_{w,M}$ does not depend on $N$. Put
$$
 r_N=\operatorname{rank}T_N,\quad r'_M=\mathcal D^{-1}\sum_wd_w\operatorname{rank}T'_{w,M},\quad
 \ell(N)=\log\|T_N\|,\quad\ell'(M)=\log\max_w\|T'_{w,M}\| .
$$
Single operators $T'_{w,M}$ may vanish, but for each $M$ not all of them, since $f>0$. So $\ell'(M)$ is finite. The number $r_N\ge1$ is an integer, and $r'_M\ge\mathcal D^{-1}$ need not be an integer and can be smaller than one. The *finite-size energy* is $c_N=\ell(1)-\ell(N)/N$. If $\ell(N)=\varphi N+\kappa/N$ then $c_N=\kappa(1-N^{-2})$. For real $\beta$ the function $e^{\beta NM}f$ is again a record, with the same ranks and the same $c_N$.

**Faces.** Let $u\ne0$ be any object, with dual $\bar u$ and standard cups $R:1\to\bar uu$, $\bar R:1\to u\bar u$. It need not be simple or self-dual. For $F\in\operatorname{End}(u\bar u)$ and $G\in\operatorname{End}(\bar uu)$ the quarter turns are
$$
 S(F)=(R^*\otimes1_{\bar uu})(1_{\bar u}\otimes F\otimes1_u)(1_{\bar uu}\otimes R)\in\operatorname{End}(\bar uu),\qquad
 S'(G)=(\bar R^*\otimes1_{u\bar u})(1_u\otimes G\otimes1_{\bar u})(1_{u\bar u}\otimes\bar R)\in\operatorname{End}(u\bar u).
$$
A pair $(F,G)$ is *positive in both readings* if $F,G,S(F),S'(G)\ge0$. Its checkerboard torus with $N$ cells and $M$ periods has $F$ inside each cell $u\bar u$ and $G$ on the pair $\bar uu$ across each cell boundary. Let $f(N,M)$ be its amplitude in the unit puncture, that is the trace over $\operatorname{Hom}(1,(u\bar u)^N)$.

**Output PR155.0.** *Let $(F,G)$ be positive in both readings. Then either $f$ vanishes for all $N,M$, or $f$ is a record with*
$$
 r_N\le h_N(u):=\dim\operatorname{Hom}\big(1,(u\bar u)^N\big)\le d_u^{2N},\qquad r'_M\le d_u^{2M}.            \tag{2}
$$

**⟨1⟩1.** The first equality of (1) holds with $T_N=A_N^{1/2}B_NA_N^{1/2}\ge0$ on $\operatorname{Hom}(1,(u\bar u)^N)$, where $A_N$ is postcomposition with $F^{\otimes N}$ and $B_N=L_u^{-1}\,(G^{\otimes N}\circ\,\cdot\,)\,L_u$.

**Proof.** $L_u:\operatorname{Hom}(1,uV)\to\operatorname{Hom}(1,Vu)$ with $uV=(u\bar u)^N$, $Vu=(\bar uu)^N$ is unitary by A1 item 1. So $A_N,B_N\ge0$. One period acts as $B_NA_N$. The trace of $(B_NA_N)^M$ is that of $T_N^M$ by cyclicity.

**⟨1⟩2.** Coordinates. Put $F$ at the points $(i,j)\in\mathbb Z/2N\times\mathbb Z/2M$ with $i,j$ both even and $G$ at those with $i,j$ both odd. Join $(i,j)$ to $(i\pm1,j+1)$ by a straight edge. Time is $j$. This embedded diagram has the trace of step 1 in the unit puncture, for every $N,M\ge1$.

**Proof.** Each edge lies in the interior of its own unit square, so all edges are distinct, also when $N=1$ or $M=1$. $F$ at $(i,j)$ emits $u$ to the upper left and $\bar u$ to the upper right. $G$ receives $\bar u$ from the lower left and $u$ from the lower right, and emits $\bar u$ to the upper left and $u$ to the upper right. $F$ receives $u$ from the lower left and $\bar u$ from the lower right. So the labels match on every edge. Read a row of $F$ with the spatial cut at $i=-1$ and a row of $G$ with the cut at $i=0$, in one lift of the space circle. Above a row of $F$ the cut moves from $-1$ to $0$ and passes only the first strand, at $i=-\frac12$, labelled $u$. This is $L_u$. Above the row of $G$ it moves back and passes only the last strand, again labelled $u$. This is $L_u^{-1}$. The net displacement of the cut in one period is zero.

**⟨1⟩3.** Read the diagram with $t=i$ as time and $x=-j$ as space, the rightward quarter turn. In the puncture $w$ its trace is $\operatorname{Tr}(T'_{w,M})^N$, where $T'_{w,M}=A'^{1/2}B'A'^{1/2}\ge0$ on $\operatorname{Hom}(Fw,(\bar uu)^M)$, $A'$ is postcomposition with $S(F)^{\otimes M}$ and $B'=L_{\bar u}^{-1}\,(S'(G)^{\otimes M}\circ\,\cdot\,)\,L_{\bar u}$ for the bend $L_{\bar u}$ in the puncture $w$.

The proof of this step follows addition R1 of the first review, checked by the author.

> **⟨2⟩1.** Order the legs on each side of a coupon by increasing $x$, that is from upper to lower. In the new reading a coupon in an even column has input and output type $\bar u,u$, and a coupon in an odd column has input and output type $u,\bar u$.
>
> **Proof.** A leg keeps its label if it is traversed upwards in $j$ when $t$ increases, and it is replaced by its dual if it is traversed downwards. At an even coupon $F$ the upper left leg, labelled $u$, and the lower right leg, labelled $\bar u$, are traversed downwards. They become $\bar u$ and $u$. The lower left leg $u$ and the upper right leg $\bar u$ are traversed upwards and keep their labels. So the inputs are $\bar u,u$ and the outputs are $\bar u,u$. At an odd coupon $G$ the original labels $u,\bar u$ are exchanged and the directions are the same.
>
> **⟨2⟩2.** With this order the coupons are $S(F)$ in even columns and $S'(G)$ in odd columns.
>
> **Proof.** In the formula for $S(F)$, $1_{\bar uu}\otimes R$ creates a pair $\bar u,u$ after the two inputs. Its $\bar u$ is the lower right input of $F$ and its $u$ is the lower output. The second input $u$ is the lower left input of $F$. The upper left output $u$ of $F$ is closed against the first input $\bar u$ by $R^*$. The upper right output $\bar u$ of $F$ is the upper output. These are the legs of ⟨2⟩1. For $G$ exchange $u,\bar u$ and use $\bar R$.
>
> **⟨2⟩3.** The two recuts in one period are $L_{\bar u}$ and $L_{\bar u}^{-1}$.
>
> **Proof.** Cut the space circle at $x=-1$ near even columns and at $x=0$ near odd columns, in one lift. The strands between columns cross at half-integers $x$. At $t=\frac12$ the cut moves from $-1$ to $0$ and passes only the strand at $x=-\frac12$. It is the first strand of the word $(\bar uu)^M$ and has type $\bar u$ by ⟨2⟩1. Moving the first strand to the end is $L_{\bar u}$, and the word becomes $(u\bar u)^M$. At $t=\frac32$ the cut moves back and passes only the last strand of $(u\bar u)^M$, again $\bar u$. This is $L_{\bar u}^{-1}$. The net displacement over a period is zero, also for $M=1$, so no full turn of the puncture occurs. By A1 item 1 both are unitary in every puncture $w$, for every object $u$. No identification of $u$ with $\bar u$ is used.
>
> **⟨2⟩QED.** By [A52.1 ⟨1⟩1](../../turned-ring.md#1-changing-the-direction-of-the-trace) the cuts may be moved off the coupons as in ⟨2⟩3. One period is $B'A'$ by ⟨2⟩2–3. Both factors are positive by hypothesis. Use cyclicity as in step 1.

**⟨1⟩4.** (1) holds for all $N,M\ge1$.

**Proof.** Take the rightward turn of step 3 as the fixed quarter turn of A52.1. The third identity in [A60.1 (1)](../../cup-pressure.md#1-the-weight-of-the-unit-coordinate) is $f_1=\mathcal D^{-1}\sum_wd_wg_w$ for the ordinary traces of one oriented diagram in the two readings. Insert steps 1–3.

**⟨1⟩5.** If $f(N_0,M_0)=0$ for one shape, then $f$ vanishes identically.

**Proof.** $T_{N_0}\ge0$ and $\operatorname{Tr}T_{N_0}^{M_0}=0$ give $T_{N_0}=0$. So $f(N_0,M)=0$ for all $M$. In the turned sum all terms are nonnegative and $d_w>0$, so $T'_{w,M}=0$ for all $w,M$. Then $f=0$ by (1).

**⟨1⟩6.** (2) holds.

**Proof.** The multiplicity of the unit in $X$ is at most $d_X$, because every simple summand has dimension at least one. For the second bound $\sum_wd_w\dim\operatorname{Hom}(Fw,X)=\mathcal D\,d_X$ by the finite identity [A73.2 ⟨1⟩3 ⟨2⟩2](../../turned-components.md#2-how-many-different-labels-see-the-vacuum) and additivity in $X$. That step uses only [L6 §2 item 1](../../tube-product.md#2-results) and none of the analytic hypotheses of A73.2. Take $X=(\bar uu)^M$.

**⟨1⟩QED.** Steps 1–6. All multiplicities and the associator of $\mathcal C$ are arbitrary. The Hom spaces and bends use the given category throughout.

## 2. Blocking, returns and the cost of a finite-size energy

**Blocking.** For a record $f$ and $b\in\mathbb N$ put $f^{[b]}(N,M)=f(bN,bM)$. This is again a record, with $T_{bN}^{\,b}$ and $(T'_{w,bM})^b$ in (1). It groups $b$ cells into one reference cell and $b$ periods into one reference period, and it discards nothing. Its ranks are $r_{bN}$ and $r'_{bM}$.

**Definition (exact return).** $f^\sharp$ is an *exact return* of $f$ by the integer factor $b\ge2$ if for one real number $\beta$
$$
 f^\sharp(N,M)=e^{-\beta NM}f(bN,bM)\qquad\text{for all }N,M\ge1 .                                              \tag{3}
$$
The scalar $\beta$ is common to all shapes. It may differ from one step to the next. Such an $f^\sharp$ is automatically a record. The content lies in any bound on its ranks.

**Output PR155.1.** *(a) A record determines the nonzero spectrum of each $T_N$ with multiplicity, and $r'_M,\ell'(M)$ for each $M$. If (3) holds then $r^\sharp_N=r_{bN}$ and $r'^\sharp_M=r'_{bM}$, for every presentation of $f^\sharp$.*

*(b) For every record and all $N,M\ge1$*
$$
 M\,c_N\le\log r'_M+\tfrac1N\log(\mathcal D\,r_N),\qquad
 -M\,c_N\le\tfrac1N\log r'_M+\log(\mathcal D\,r_1) .                                                          \tag{4}
$$
*In particular, if $c_N\ne0$ for one $N$, then $\liminf_{M\to\infty}M^{-1}\log r'_M\ge|c_N|$. An exact return by $b$ then has $r'^\sharp_1=r'_b$, exponentially large in $b$.*

*(c) Let $f$ be the record of a pair with $F,G$ positive definite on a strand $u$ with $d_u>1$, positive in both readings. Suppose an exact return of $f$ by $b\ge2$ is the record of some pair on a strand $v$. Then $d_v\ge d_u^{\,b}$. So $v=u$ is impossible, already for one step.*

**⟨1⟩1.** (a) holds.

**Proof.** Two finitely supported positive measures on $(0,\infty)$ whose $M$th moments agree for all $M\ge1$ are equal, since the functions $M\mapsto x^M$ on $\mathbb N$ for distinct $x>0$ are linearly independent. For fixed $N$ apply this to the counting measure of the nonzero eigenvalues of $T_N$. For fixed $M$ apply it to the measure with mass $d_w/\mathcal D$ at each nonzero eigenvalue of $T'_{w,M}$, using all powers $N\ge1$. Its total mass is $r'_M$ and the top of its support is $e^{\ell'(M)}$. Compare any presentation of $f^\sharp$ with that of $e^{-\beta NM}f^{[b]}$.

**⟨1⟩2.** For all $N,M\ge1$
$$
 e^{M\ell(N)}\le f(N,M)\le r_N\,e^{M\ell(N)},\qquad
 \mathcal D^{-1}e^{N\ell'(M)}\le f(N,M)\le r'_M\,e^{N\ell'(M)} .                                              \tag{5}
$$

**Proof.** Bound each sum in (1) below by one largest term and above by the total mass times the largest term. In the turned sum the largest term has mass $d_w/\mathcal D\ge1/\mathcal D$. This does not need $r'_M\ge1$.

**⟨1⟩3.** For all $N_1,N_2,M\ge1$
$$
 M\Big(\frac{\ell(N_1)}{N_1}-\frac{\ell(N_2)}{N_2}\Big)\le\frac{\log r'_M}{N_1}+\frac{\log(\mathcal D\,r_{N_2})}{N_2}.
$$

**Proof.** By (5) at $(N_1,M)$, $M\ell(N_1)\le\log r'_M+N_1\ell'(M)$. By (5) at $(N_2,M)$, $N_2\ell'(M)\le\log(\mathcal D\,r_{N_2})+M\ell(N_2)$. Divide the first by $N_1$ and the second by $N_2$, and add.

**⟨1⟩4.** (b) holds.

**Proof.** Take $(N_1,N_2)=(1,N)$ and $(N,1)$ in step 3. For the lower limit divide by $M$ with $N$ fixed. The first line of (4) gives it for $c_N>0$. For $c_N<0$ the second gives the lower limit $N|c_N|\ge|c_N|$. For the return use (a).

**⟨1⟩5.** (c) holds.

> **⟨2⟩1.** For $K\ge1$, $h_{2K}(u)\ge d_u^{4K}/\mathcal D$.
>
> **Proof.** $X=u\bar u$ is self-dual. With $m_i=\dim\operatorname{Hom}(i,X^K)$ one has $h_{2K}(u)=\dim\operatorname{End}(X^K)=\sum_im_i^2$ and $\sum_id_im_i=d_u^{2K}$. Use Cauchy–Schwarz.
>
> **⟨2⟩2.** $r_{bN}=h_{bN}(u)$.
>
> **Proof.** $F^{\otimes bN}$ and $G^{\otimes bN}$ are positive definite, so $A_{bN},B_{bN}$ and $T_{bN}$ in PR155.0 ⟨1⟩1 are invertible.
>
> **⟨2⟩QED.** For even $N$, step 1 and (2) for $v$ give $d_u^{2bN}/\mathcal D\le r_{bN}=r^\sharp_N\le d_v^{2N}$. Take $N$th roots and let $N\to\infty$ through even numbers.

**⟨1⟩QED.** Steps 1, 4 and 5.

**Remark.** The bound in (c) is the dimension of the untruncated side of the block, an alternating word of $b$ strands $u,\bar u$.

## 3. Orbits of exact returns

**Inputs.** Fix an integer $a\ge2$. Let $f_k$, $k\ge0$, be records such that $f_{k+1}$ is an exact return of $f_k$ by the factor $a$, with a scalar $\beta_k$ that may depend on $k$. The presentations, and any faces behind them, may change at every step. Assume
$$
 \liminf_{k\to\infty}a^{-k}\log r_1(f_k)\le0,\qquad\liminf_{k\to\infty}a^{-k}\log r'_1(f_k)\le0 .              \tag{S}
$$
Both lower limits are then zero, since $r_1\ge1$ and $r'_1\ge\mathcal D^{-1}$. They may be reached along different subsequences. By PR155.1 (a), $r_1(f_k)=r_{a^k}(f_0)$ and $r'_1(f_k)=r'_{a^k}(f_0)$. So (S) is a condition on the seed. It holds if both ranks at reference size one stay bounded along the orbit.

**Output PR155.2.** *(a) For each $k$ there is a real $\varphi_k$ with $\ell_k(N)=\varphi_kN$ and $\ell'_k(M)=\varphi_kM$ for all $N,M\ge1$. So all finite-size energies vanish.*

*(b) $g_k(N,M)=e^{-\varphi_kNM}f_k(N,M)$ is at least one, does not increase in $N$ or in $M$, and $g_{k+1}(N,M)=g_k(aN,aM)$.*

*(c) $\mathcal L(f_k)=g_k(1,1)=\operatorname{Tr}T^{(k)}_1/\|T^{(k)}_1\|$ does not increase in $k$. If $\mathcal L(f_{k+1})=\mathcal L(f_k)$ for one $k$, then $g_j(N,M)=m$ for all $j\ge k$ and all $N,M$, with one integer $m\ge1$.*

*(d) In every case there is an integer $m\ge1$ with $g_k(N,M)\downarrow m$ for all $N,M$. For fixed $N$ and all late $k$, exactly $m$ eigenvalues of $T_N^{(k)}$ exceed half its top. Relative to the top they tend to one, and the sum of all the others tends to zero.*

**⟨1⟩1.** $c_N(f_k)=0$ for all $k$ and $N$.

**Proof.** For fixed $k$ and either rank $R_t=r_1(f_t)$ or $R_t=r'_1(f_t)$,
$$
 a^{-j}\log R_{k+j}=a^k\,a^{-(k+j)}\log R_{k+j},\tag{6}
$$
so (S) gives $\liminf_ja^{-j}\log R_{k+j}=0$. Apply (4) to $f_k$ with $M=a^j$. By PR155.1 (a), $r'_{a^j}(f_k)=r'_1(f_{k+j})$. Divide by $a^j$ and let $j\to\infty$ along a sequence that realises this lower limit for the turned rank. The terms with $r_N$ and $r_1$ of the fixed record $f_k$ tend to zero. So $c_N\le0$ and $-c_N\le0$. Put $\varphi_k=\ell_k(1)$, so $\ell_k(N)=\varphi_kN$.

**⟨1⟩2.** $g_k(N,M)=\sum_iq_i^M$ with $q_i\in(0,1]$ and $\max_iq_i=1$. So $g_k\ge1$ and $g_k$ does not increase in $M$.

**Proof.** The $q_i$ are the nonzero eigenvalues of $e^{-\varphi_kN}T^{(k)}_N$. Use step 1.

**⟨1⟩3.** $g_k(N,M)=\mathcal D^{-1}\sum_wd_w\sum_iq'^{\,N}_{w,i}$ with $q'_{w,i}\in(0,1]$ and $\max q'_{w,i}=1$. So $g_k$ does not increase in $N$, and $\ell'_k(M)=\varphi_kM$.

> **⟨2⟩1.** No $q'_{w,i}$ exceeds one.
>
> **Proof.** The $q'_{w,i}$ are the nonzero eigenvalues of $e^{-\varphi_kM}T'^{(k)}_{w,M}$. If one of them is $q'>1$, then $g_k(a^j,M)\ge\mathcal D^{-1}q'^{\,a^j}$ for all $j$, since $d_w\ge1$. By step 2, $g_k(a^j,M)\le r_{a^j}(f_k)=r_1(f_{k+j})$. So $a^{-j}\log r_1(f_{k+j})\ge\log q'-a^{-j}\log\mathcal D$ for all $j$. By (6) for the direct rank this contradicts the first condition in (S). The subsequence need not be the one in step 1.
>
> **⟨2⟩2.** Their maximum is one.
>
> **Proof.** There are finitely many. If all were below one, $g_k(N,M)\to0$ as $N\to\infty$, against $g_k\ge1$.
>
> **⟨2⟩QED.** Steps ⟨2⟩1–2. The weights $d_w/\mathcal D$ may be smaller than one. Only their positivity is used for the monotonicity.

**⟨1⟩4.** $\varphi_{k+1}=a^2\varphi_k-\beta_k$ and $g_{k+1}(N,M)=g_k(aN,aM)$. So (a) and (b) hold.

**Proof.** By PR155.1 (a) and (3), $\ell_{k+1}(N)=-\beta_kN+a\,\ell_k(aN)=(a^2\varphi_k-\beta_k)N$. Insert this in (3). Use steps 1–3.

**⟨1⟩5.** Put $m=\inf_{N,M}g_0(N,M)$. Then $g_k(N,M)\downarrow m$ for all $N,M$, and $m$ is an integer at least one.

**Proof.** By step 4, $g_k(N,M)=g_0(a^kN,a^kM)$, which does not increase in $k$ by (b). Given $(N',M')$ take $k$ with $a^kN\ge N'$ and $a^kM\ge M'$. Then $m\le g_k(N,M)\le g_0(N',M')$. For fixed $N$ the infimum of $g_0(N,M)$ over $M$ is the multiplicity of the value one among the $q_i$, a positive integer. So $m$ is a minimum of positive integers.

**⟨1⟩6.** (c) holds.

> **⟨2⟩1.** $\mathcal L$ does not increase.
>
> **Proof.** $g_{k+1}(1,1)=g_k(a,a)\le g_k(1,a)\le g_k(1,1)$ by step 4 and (b).
>
> **⟨2⟩2.** If $\mathcal L(f_{k+1})=\mathcal L(f_k)=:m_1$, then $g_k(N,a)=m_1$ for all $N$.
>
> **Proof.** The three numbers in ⟨2⟩1 agree. From $g_k(a,a)=g_k(1,a)$ and step 3 at $M=a$, $\sum_{w,i}d_w(q'_{w,i}-q'^{\,a}_{w,i})=0$ with nonnegative terms. So all $q'_{w,i}$ at $M=a$ equal one, and $g_k(N,a)$ does not depend on $N$.
>
> **⟨2⟩3.** Then $g_k(N,M)=m_1$ for all $N,M$.
>
> **Proof.** $m_1=g_k(N,a)\le g_k(N,1)\le g_k(1,1)=m_1$. So $\sum_i(q_i-q_i^a)=0$ for the $q_i$ of step 2 at this $N$, and all $q_i=1$. Hence $g_k(N,M)=g_k(N,1)=m_1$ for all $M$.
>
> **⟨2⟩QED.** By step 4 the same holds for all $j\ge k$. The constant is an integer, being a number of eigenvalues.

**⟨1⟩7.** (d) holds.

**Proof.** The limit is step 5. With the $q_i$ of step 2 for $f_k$ at $N$, $\sum_iq_i(1-q_i)=g_k(N,1)-g_k(N,2)\to0$. The terms with $q_i\le\frac12$ give $\sum_{q_i\le1/2}q_i\to0$, and those with $q_i>\frac12$ give $\sum_{q_i>1/2}(1-q_i)\to0$. So the number of $q_i>\frac12$ differs from $g_k(N,1)$ by a null sequence. It is an integer, and $g_k(N,1)\to m$.

**⟨1⟩QED.** Steps 1–7.

**Consequence.** A record in the sense of §1 that is an exact return of itself by some factor $a\ge2$ has the form $m\,e^{\varphi NM}$ with an integer $m\ge1$. For the constant orbit (S) says only that $r_1$ and $r'_1$ are finite, which is part of the definition. Then $g_0=g_k\to m$.

## 4. Errors that tend to zero

**Inputs.** Fix $a\ge2$, the list $(d_w)$ with $\mathcal D$, and two functions $\rho_N,\rho'_M\ge1$. Let $\mathfrak F$ be the set of all records with $r_N\le\rho_N$ and $r'_M\le\rho'_M$ for **all** $N,M$. For a finite set $\Sigma\subset\mathbb N^2$ of shapes containing $(1,1)$, the *return error* between two records is
$$
 \delta_\Sigma(f,f')=\min_{\beta\in\mathbb R}\ \max_{(N,M)\in\Sigma}\big|\log f'(N,M)-\log f(aN,aM)+\beta NM\big| .
$$
One scalar $\beta$ serves all of $\Sigma$. It is chosen afresh for each pair, so it may vary along a sequence.

**Output PR155.3.** *(a) Let $f_k\in\mathfrak F$ satisfy $\delta_\Sigma(f_k,f_{k+1})\to0$ for each finite $\Sigma\ni(1,1)$. No rate and no uniformity in $\Sigma$ is assumed. Then $c_N(f_k)\to0$ for each $N$. After division by bulk scalars every subsequence has a further subsequence that converges at every shape, and its limit starts an infinite orbit of exact returns in $\mathfrak F$, to which PR155.2 applies.*

*(b) For every $\delta>0$ and $N_0\ge2$ there are a finite $\Sigma\ni(1,1)$, an $\varepsilon>0$ and an $n\ge1$, depending only on $a,\rho,\rho',(d_w),\mathcal D,\delta,N_0$, with the following property. If $f_0,\dots,f_n\in\mathfrak F$ and $|c_N(f_0)|\ge\delta$ for some $N\le N_0$, then $\delta_\Sigma(f_k,f_{k+1})>\varepsilon$ for at least one $k<n$.*

**⟨1⟩1.** Normalise each record by a bulk scalar to $\ell(1)=0$. Then for each shape $\log f(N,M)$ is bounded uniformly over $\mathfrak F$.

**Proof.** (5) gives $M\ell(N)-N\ell'(M)\le\log r'_M\le\log\rho'_M$ and $N\ell'(M)-M\ell(N)\le\log(\mathcal D\rho_N)$. Both bounds are nonnegative. Let $K(N,M)$ be their maximum. Then $|\ell'(1)|\le K(1,1)$ and $|\ell(N)|\le N|\ell'(1)|+K(N,1)$. Use the first half of (5).

**⟨1⟩2.** Every sequence of normalised records in $\mathfrak F$ has a subsequence that converges at every shape to a normalised record in $\mathfrak F$. Along it $\ell(N)$ and $c_N$ converge to those of the limit.

> **⟨2⟩1.** A subsequence converges at every shape to a positive function $f$.
>
> **Proof.** Step 1 and a diagonal argument over the countable set of shapes.
>
> **⟨2⟩2.** After a further subsequence, the first equality in (1) holds for $f$ with rank at most $\rho_N$, and $\ell(N)$ converges.
>
> **Proof.** Fix $N$. Order the nonzero eigenvalues of $T_N$ and pad by zeros to a list of length $\lfloor\rho_N\rfloor$. Each is at most $f(N,1)$, hence bounded. Let the lists converge. Their power sums converge for every $M\ge1$, so the limit list represents $f(N,\cdot)$. A nonzero limit comes from nonzero entries, so the rank bound persists. The largest entry has a nonzero limit, since $f>0$. Do this for all $N$ by a diagonal argument.
>
> **⟨2⟩3.** After a further subsequence, the second equality in (1) holds for $f$ with total weight at most $\rho'_M$.
>
> **Proof.** Fix $M$. For each of the finitely many $w$, $\operatorname{rank}T'_{w,M}\le\mathcal D\rho'_M/d_w$, and each eigenvalue is at most $\mathcal Df(1,M)/d_w$. Pad and pass to the limit for each $w$ separately, keeping the weights $d_w/\mathcal D$ fixed. Eigenvalues that tend to zero are dropped, which can only lower the weight. The weight may be smaller than one.
>
> **⟨2⟩QED.** The normalisation $\ell(1)=0$ passes to the limit by ⟨2⟩2.

**⟨1⟩3.** $\delta_\Sigma$ is continuous along such convergent sequences of pairs, and it does not change when either record is multiplied by a bulk scalar.

**Proof.** Bulk scalars are absorbed in $\beta$. By step 1 the data on the finite set $\Sigma$ are uniformly bounded. As $(1,1)\in\Sigma$, the maximum is at least $|\beta|$ minus a constant. So the minimum is attained in a fixed compact interval, on which the maximum converges uniformly in $\beta$.

**⟨1⟩4.** Let $h_j\in\mathfrak F$, $j\ge0$, with $\delta_\Sigma(h_j,h_{j+1})=0$ for all finite $\Sigma\ni(1,1)$. Then each $h_{j+1}$ is an exact return of $h_j$, and PR155.2 applies.

**Proof.** The shape $(1,1)$ alone fixes the minimising $\beta$ when the minimum is zero. So the same $\beta_j$ serves every $\Sigma$, and (3) holds for all shapes. (S) holds because the ranks at size one are bounded by $\rho_1$ and $\rho'_1$.

**⟨1⟩5.** (a) holds.

**Proof.** Given a subsequence, use step 2 for all shifts and a diagonal argument to find $k_i\to\infty$ such that, for every $j\ge0$, the normalised $f_{k_i+j}$ converge to some $h_j\in\mathfrak F$. By step 3 all $\delta_\Sigma(h_j,h_{j+1})$ vanish. Apply step 4. By PR155.2 (a), $c_N(h_0)=0$, so $c_N(f_{k_i})\to0$. As the first subsequence was arbitrary, $c_N(f_k)\to0$.

**⟨1⟩6.** (b) holds.

**Proof.** Otherwise there is for every $i\ge1$ a chain $f^{(i)}_0,\dots,f^{(i)}_i$ in $\mathfrak F$ with all errors at most $1/i$ on $\Sigma_i=\{1,\dots,i\}^2$ and $|c_N(f^{(i)}_0)|\ge\delta$ for some $N\le N_0$. Pass to one fixed $N$. For each $j$ the record $f^{(i)}_j$ is defined for $i\ge j$. Extract limits $h_j\in\mathfrak F$ for all $j\ge0$ as in step 5. For fixed $\Sigma$ and $j$, $\delta_\Sigma\le\delta_{\Sigma_i}\le1/i$ once $\Sigma\subset\Sigma_i$ and $i>j$. So step 4 applies and $c_N(h_0)=0$, against $|c_N(h_0)|\ge\delta$. The argument uses the category only through the numbers $(d_w)$ and $\mathcal D$ in (1).

**⟨1⟩QED.** Steps 1–6.

**What the floor is uniform in.** First $a,\rho,\rho',(d_w),\mathcal D,\delta,N_0$ are fixed. Then one $\Sigma$, one $\varepsilon$ and one $n$ serve all chains of length $n$ in $\mathfrak F$ whose first record satisfies $|c_N(f_0)|\ge\delta$ for some $N\le N_0$. For face pairs on strands with $d_u\le\Delta$ take $\rho_N=\Delta^{2N}$ and $\rho'_M=\Delta^{2M}$ by (2). With the list $(d_w)$ fixed, this covers all such strands, all multiplicities, all pairs that are positive in both readings with nonvanishing unit amplitude, and any change of strand and face from step to step. The proof is by compactness and gives no value. It gives no floor for a single step, and no uniformity when $\Delta$, the $\rho$ or the list $(d_w)$ vary.

## 5. Three different finiteness statements

**A finite seed.** For a pair of faces positive in both readings the two transfer ranks are finite at every size, and PR155.0 gives a record if the unit amplitude is nonzero at some shape. This does not imply (S). The ranks of the $k$th exact return at reference size one are $r_{a^k}(f_0)$ and $r'_{a^k}(f_0)$. For $F,G$ positive definite and $d_u>1$ the first is $h_{a^k}(u)$. It grows exponentially in $a^k$ by PR155.1 ⟨1⟩5 ⟨2⟩1, because $h_N(u)$ does not decrease in $N$. The latter holds since $u\bar u$ contains the unit.

**Cell blocking.** Exact returns always exist, namely $f^{[a^k]}$ times any bulk scalar. Their ranks are the ones just listed. By PR155.1 (a) these two numbers do not depend on the presentation. Power sums see all nonzero levels in the direct reading, and in the turned reading only the total weight at each nonzero level. They see neither kernels nor, for an abstract record, the ranks in single turned punctures.

**A return at fixed dimension.** This asks that the same amplitudes have complete two-way presentations whose ranks at each size are bounded in $k$. A face pair on a strand of bounded dimension supplies such bounds by (2). PR155.2 describes all of these. (S) is weaker than boundedness. If some $c_N(f_0)\ne0$, then (4) gives a positive lower exponential rate for the turned rank, so (S) fails. The converse is not claimed. That (S) cannot be dropped for abstract records is shown by diagnostic R2 of the [first review](../../reviews/reconstruction/finite-return-rank/review-sol.md), which the author has checked.

**Restricted sizes.** Suppose power presentations as in (1) and the return (3) are known only for $N,M\in n_0\mathbb N$, with exponents $M$ and $N$ in $n_0\mathbb N$. Put $\tilde f(N,M)=f(n_0N,n_0M)$. This is a record with $T_{n_0N}^{\,n_0}$ and $(T'_{w,n_0M})^{n_0}$, and it returns by the same factors with the scalar $n_0^2\beta$. PR155.1 (a), (b), PR155.2 and PR155.3 apply to $\tilde f$ when their own hypotheses hold for $\tilde f$, with the ranks $r_{n_0N},r'_{n_0M}$ and $\tilde c_N=n_0\big(\ell(n_0)-\ell(n_0N)/N\big)$. Nothing follows at other sizes. A statement on strands still needs its face hypotheses.

## 6. What does not follow

1. **Nothing about finite retained variables with memory.** Let a step integrate out part of the blocked ring exactly, so that the closed numbers are kept up to one area scalar. The closed amplitude is then still $\operatorname{Tr}T_{bN}^{\,bM}$ with that scalar. The number $r_{bN}$ is the dimension of the positive support of the **whole** blocked transfer. The retained dimension alone gives no upper bound on this rank. Even when a full family of words with intermediate times returns as in [PR149 (R)](../transfer-readout/return.md#1-the-data-and-their-generator), applying PR155.2 or PR155.3 still requires the growth condition (S) or the bounds of §4, respectively, on the complete presentations. These rank results give no estimate of the memory length. In particular they do not exclude an exact return of words at a fixed retained dimension with unbounded memory. A partial trace alone supplies neither a tensor factorisation of a fusion space nor an exact return of words. Also $r_{bN}$ is no lower bound on hidden states in other descriptions with weighted boundaries or a memory kernel. Diagnostic R3 of the [first review](../../reviews/reconstruction/finite-return-rank/review-sol.md), checked by the author, shows at the level of traces in one direction that retained dimension one is compatible with a limit that needs infinitely many levels.
2. **Nothing against a limit with infinitely many levels.** Along the exact returns of a finite seed the ranks may grow exponentially in the block length. If the normalised amplitudes of such a seed converge at every shape, PR155 does not say that the limit is a record in the sense of §1. It neither constructs nor excludes a limit with infinitely many levels.
3. **Nothing about PR0.** The conjecture fixes one finite-range interaction and lets the ring grow. It contains no hypothesis of a two-way return at all shapes with bounded or slowly growing ranks. PR155 gives no bound on a selection, a gap, a heat trace or a preparation there, and no obstruction.
4. **Only closed amplitudes in the unit puncture without marks.** PR155.0 produces the turned puncture traces of one face diagram. No return of the original amplitudes in another puncture is assumed or concluded, and no compatibility with marks. The integer limit does not show that marked words, their products, the local operations or the faces converge. It identifies neither a topological nor a conformal theory. The integer $m$ is the late number of levels near the top of $T_N^{(k)}$ at each fixed $N$, in the sense of PR155.2 (d).
5. **One bulk scalar.** A correction by $\exp h(N,M)$ is outside (3) unless $h$ is one multiple of $NM$. Arbitrary corrections could enforce any apparent return. In §4 the error is what remains on the chosen shapes after one multiple of $NM$ has been fitted. The proofs also need positive operators, positive weights and all powers in both readings.
6. **No monotonicity claim beyond (S).** PR155.2 (b) rests on both linear laws, $\ell_k(N)=\varphi_kN$ and $\ell'_k(M)=\varphi_kM$. It is not claimed for records with exponentially growing finite ranks, nor for infinite rank.

**Relation to PR149.** [RT3](../transfer-readout/return.md#3-what-the-closed-traces-already-decide) assumes trace-class heats in every puncture at all positive aspects, one common factor $e^{\kappa b}$, the full quarter turn with its unit column, and data on the joint ground. If that ground is simple and in the unit puncture and $\mathcal D>1$, it gives $\kappa>0$, infinitely many levels in every puncture and the leading heat asymptotics. PR155 uses only the unit amplitude with its weighted turned presentation, for integer shapes. It assumes no ground hypothesis, allows the data to change at every step and treats errors. PR155.1–3 give no sectorwise return or heat asymptotic in the original nonunit punctures. RT3 gives sectorwise heat asymptotics under its full turn and ground hypotheses, while PR155 bounds ranks of integer power presentations and studies their exact and approximate returns.

## 7. Inputs

| Input | Used in |
|---|---|
| [A1 §1 and item 1](../../annulus-lattice.md#2-results), standard duals and the unitary bend in every puncture | PR155.0 ⟨1⟩1–3 |
| [A52.1 §1](../../turned-ring.md#1-changing-the-direction-of-the-trace), the two readings of an oriented diagram with arbitrary coupons, moving cuts in ⟨1⟩1 | PR155.0 ⟨1⟩2–4 |
| [A60.1 (1)](../../cup-pressure.md#1-the-weight-of-the-unit-coordinate), third identity | PR155.0 ⟨1⟩4 |
| [A73.2 ⟨1⟩3 ⟨2⟩2](../../turned-components.md#2-how-many-different-labels-see-the-vacuum) through [L6 §2 item 1](../../tube-product.md#2-results), $\sum_wd_w\dim\operatorname{Hom}(Fw,i)=\mathcal Dd_i$ | PR155.0 ⟨1⟩6 |
| PR155.0 ⟨1⟩1 and (2), duality and additive and multiplicative dimensions in $\mathcal C$ | PR155.1 (c), the application to faces after PR155.3 |

PR155.1 (a), (b), PR155.2 and PR155.3 use no further categorical input. They hold for any finite list of weights $d_w\ge1$ and any $\mathcal D\ge1$ in (1). No numerics were used.
