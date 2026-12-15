# Can a shallow wavelet keep even a fixed part of the vacuum?

*15 December 2026. W58. Proof by GPT-6.3 Astra, checked independently by Sol. See the [review](reviews/seam-conditioning.md).*

**Question.** An inserted vacancy leaves a local projection that kills every vector in the image. If many vacancies are inserted at once, can the best squared overlap with the ground state still stay positive?

**Answer in brief.** With a positive density of inserted vacancies and bounded spread, the weight of the entire image is at most $N^{-1+o(1)}$ on a ring of $2N$ strands. Even to keep a fixed positive weight one needs at least order $\sqrt{\log N/\log\log N}$ spread. The proof estimates a local vacuum measurement conditional on any projection on the remainder of a half-ring. It requires no clustering assumption.

## 1. Statement

Keep the periodic negative cup vacuum of [W57](seam-derivatives.md), in the total-unit space of [G3](vacuum-circle.md). Write $\omega(Z)=\langle\Omega,Z\Omega\rangle$ and let $d>1$. Constants $C_d$ can increase from one line to the next.

**W58.1.** On an oriented half-ring of $N$ strands, let $q$ be a nonzero projection on its first $k$ strands and $p$ any projection in the algebra of the remaining $N-k$ strands. If $a=\omega(p)>0$, then
$$
\omega(pq)\ \ge\ a^2\big[(k+1)(1+\log(1/a))\big]^{-C_d k^2}. \tag{1}
$$
This includes arbitrary gaps and arbitrary joint tests on the tail.

**W58.2.** Let $q_i$ be nonzero projections in disjoint arcs of at most $k$ strands, all in one half-ring. For $s\ge1$ such tests,
$$
\omega\left(\prod_{i=1}^s(1-q_i)\right)
\ \le\ \frac{[(k+1)(1+\log s)]^{C_d k^2}}{s}. \tag{2}
$$
In particular for $k^2\log(k+1)=o(\log s)$ this is at most $s^{-1+o(1)}$.

**W58.3.** Insert at least $\delta N$ vacant cells with $\delta>0$ fixed and apply any unitary circuit as in [W17 §4](faithful.md#4-what-this-says-about-wavelet-banks). Use $k$ as a common bound in strands on the length of the support intervals of the conjugated single-detail projections, each interval containing its original cell. With $k^2\log(k+1)=o(\log N)$, the squared overlap with $\Omega$ of **every** unit vector in the image is at most $N^{-1+o(1)}$. If the best weight is bounded below by a positive constant, then
$$
k\ge c_{d,\delta}\sqrt{\log N/\log\log N}
$$
for all sufficiently large $N$, with the threshold allowed to depend on that positive weight. The conclusions hold along subsequences with the respective hypothesis. In the Fibonacci doubling of [F2.3](golden-refinement.md#3-local-gates-between-blocks), take $\delta=1/2$ and $k=2(1+2D)$ for $D$ layers. The angles can depend on position and on size.

## 2. A variable final time

We use [W57 §§2–5](seam-derivatives.md#2-a-positive-contribution-from-the-seam). The reason to vary the final time is to keep even a very rare tail event $p$ visible in the derivative at zero. In the cut identify $\Omega$ with the positive Hilbert–Schmidt unit $X$. Set $L_0(Z)=hZ+Zh$, $V=d(E_1+E_{\rm R})$ and $A=\rho-L_0$. Thus $AX=VX$ and $X_t=e^{-tA}X=e^{th'}Xe^{th'}$ where $h'=h-\rho/2$. We need
$$
\|X_t\|_2\le2\qquad (|t|\le1/(16d)).
$$
Indeed $A^jX=C_j X$ for maps on the cut Hilbert space given by
$$
C_0=1,\qquad C_{j+1}=C_j V+[C_j,L_0].
$$
In the original ring $V$ consists of the two seam cups, and $L_0$ consists of the other bonds. After $j$ steps the supports lie within $j$ strands on either side of the two cuts. At most $4j$ internal bonds meet these supports, even if they overlap. Thus $\|C_{j+1}\|\le(2+8j)d\|C_j\|$. In particular $\|A^jX\|_2\le (8d)^j j!$, which gives the displayed bound by the exponential series.

Fix $T=1/(64d)$ and use only $|t|\le4T$. For $t$ complex, $e^{th'}X e^{\bar t h'}$ also has norm at most two there by unitary conjugation of $X_{\operatorname{Re}t}$.

## 3. Conditioning on the remaining strands

Use the positive test
$$
Y_0=p E_k(X)p,\qquad Y=Y_0/\|Y_0\|_2 .
$$
It is supported in the tail algebra and $pYp=Y$. The partial trace inequality and [W17 Step 4](faithful.md#3-proof) give
$$
\|Y_0\|_2\ge d^{-2k}\|pXp\|_2\ge d^{-2k}\|pX\|_2^2=d^{-2k}a.
$$
The second inequality also follows by pairing $X^{1/2}pX^{1/2}$ with $X$ in the trace inner product.

In the notation of W57 use $k+1$ complex time variables with $z_{k+1}=t$, and put
$$
f(z,t)=Y^{1/2}q D(z)(1_{M^k}\otimes e^{th'}X^{1/2}).
$$
For $|z_i|,|t|\le4T$, $\|f\|_2\le\sqrt2(2\sqrt d)^k$ by §2 and the rectangular trace estimate in W57. Integrate W57 (2) also in $t$, from zero to $T$. Since $Y$ has norm one in the Hilbert–Schmidt metric,
$$
d^k\int_{0<z_1<\cdots<z_k<t<T}\|f(z,t)\|_2^2\,dz\,dt
\le T\,\mathrm{Tr}(Y q X q)
\le T\|pq X\|_2=T\sqrt{\omega(pq)}. \tag{3}
$$
At $t=0$ replace $D(z)$ by the full partial-trace map $B'$ of W57 (4), changing the auxiliary object accordingly. The resulting squared norm is
$$
\mathrm{Tr}(Y q E_k(X)q)
=d^{-k}\mathrm{Tr}_{U_k}(q)\,\|Y_0\|_2
\ge d^{-3k}a .
$$
Here $q$ commutes with the tail algebra, and insertion of $p$ on each side of $E_k(X)$ under the trace gives the normalized pairing with $Y_0$. By W57 (3) and (4) and expansion in the auxiliary cup controls, a mixed derivative at the origin of total order at most $k(k-1)/2$ has norm at least
$$
\sqrt a\,\exp[-C_d k^2\log(k+1)] .
$$
The last variable has derivative order zero at this stage. This use of time zero needs no comparison of the rare event with the event at a fixed positive time.

For clarity put $b=1+\log(1/a)$ and $l=k+1$. As in W57 §5 substitute $z_i=(T/l)\sum_{j\le i}w_j$ for all $l$ variables including $t$. The loss in the derivative bound is absorbed in $C_d$. In each variable truncate the Taylor series at degree $m=\lceil A_0 l^3 b\rceil$. Estimate (6) there gives an $L^2$ norm for the polynomial on the unit cube of at least
$$
\sqrt a\,\exp[-C_d k^2\log l]\,(m+1)^{-l}(2m)^{-k(k-1)} .
$$
The error is at most $\sqrt2(2\sqrt d)^k l(4/3)^l4^{-m}$, less than half this lower bound for $A_0$ sufficiently large depending only on $d$. Indeed the logarithmic cost to beat is at most $b/2+C_d k^2\log(l b)+O(k^2\log A_0)$, whereas the available exponent is $A_0 l^3 b\log4$. Returning to the simplex costs the Jacobian $(T/l)^l$ in the squared norm. Hence its integral in (3) is at least $a(l b)^{-C_d k^2}$. Squaring (3) gives (1).

## 4. A sequence of disjoint tests

Number the intervals from right to left in their common half. At each step start the cut at the first strand of the new interval. The whole preceding product is in the tail of that half by construction. The probability $a_i$ of passing the first $i$ tests starts at $a_0=1$. If $a_s\le1/s$ there is nothing to prove. Otherwise $a_i>1/s$ throughout, and (1) with the actual width of the next interval gives
$$
a_i-a_{i+1}\ge c\,a_i^2,\qquad c=[(k+1)(1+\log s)]^{-C_d k^2}.
$$
Thus $a_{i+1}^{-1}-a_i^{-1}\ge c$ and (2) follows. If $k^2\log(k+1)=o(\log s)$ then also $k^2\log(1+\log s)=o(\log s)$. Split at $k=(\log s)^{1/4}$ to see this.

For the wavelet, it suffices to treat $k\le\delta N/16$. Choose a half containing at least $\delta N/2$ marked first strands of inserted cells and discard marks within $k$ of the ends. Each remaining test interval lies inside the half. Greedily select a disjoint family. Every selection removes at most $4k+1$ marks including itself since intersecting intervals have marks at distance at most $2k$. Thus $s\ge c_\delta N/k$. The common passing projection dominates the image projection. Equation (2) gives the asserted decay. For the converse take $k\le\sqrt{\log N}$, the other case being automatic. Then $\log s\sim\log N$ and $\log[(k+1)(1+\log s)]=O(\log\log N)$. A fixed positive lower bound in (2) forces the claimed spread. $\square$

## Scope

The proof concerns norm overlap in the periodic neutral ring. No statement about ground-state transport in weak topology, tests in nontrivial charge sectors, arbitrary entangled detail states or the sufficiency of this spread follows. The cost of conditioning in (1) need not be sharp. The only analytic inputs are W17 and W57.

## Diagnostics

The [folded tensor check](../tests/test_seam_derivatives.py) verifies the first five recurrences for $C_j$ and the pairing with a tail projection which does not commute with the cut vacuum matrix.

For the [F2 wavelet](golden-refinement.md#5-a-finite-transport-diagnostic) the quantity to measure is $\|J^*G^*\Omega_{2L}\|^2$. The squared norm is the vacuum expectation of $GJJ^*G^*$. Here $JJ^*$ is the product of the inserted bond projections, in either representation, since the disjoint cup insertions are isometries with those ranges. Hence F2.4 applies even though we are optimising over all coarse input vectors. Use the same frozen fit and size conventions as F2.

~~~
OPENBLAS_NUM_THREADS=1 python3 -B -m scripts.golden_wavelet --replay --image-weight --levels 24 --test 10 12 14
~~~

| Strands | Bare cups, best input | 24 layers, best input | 24 layers, coarse vacuum |
|---|---:|---:|---:|
| 8 to 16, fit | 0.385783 | 0.999887 | 0.999825 |
| 10 to 20 | 0.303886 | 0.999757 | 0.999677 |
| 12 to 24 | 0.239569 | 0.999643 | 0.999538 |
| 14 to 28 | 0.188956 | 0.999548 | 0.999425 |

These are squared overlaps. The [script](../scripts/golden_wavelet.py) applies the adjoint gates in reverse order. A [small check](../tests/test_golden_wavelet.py) uses the explicit columns of the isometry. At 24 layers the allowed support can cover the entire ring in this table. The calculation does not test the asymptotic decay in W58.3.
