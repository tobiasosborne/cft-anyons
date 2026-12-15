# Review of the conditional seam bound

*15 December 2026. Independent review by Sol of [W58](../seam-conditioning.md), using the reviewed [W57](../seam-derivatives.md).*

## Verdict

**W58.1–3 are accepted** for the periodic total-unit cup vacuum. The conditional loss is quadratic in the tail probability, up to the stated logarithmic factor. The disjoint-test estimate and its application to circuits with a positive density of inserted vacancies follow with the stated spread and geometry. No correction to the estimates is required.

## Final time and the conditional test

In the original ring the map $V$ consists of the two seam cups, and $L_0$ consists of the two open sums. Since $A=\rho-L_0$ and $AX=VX$, one has
$$
A(C_jX)=\big(C_jV+[C_j,L_0]\big)X.
$$
The operator $C_j$ is in the algebra supported in the first and last $j$ strands of the two halves. Multiplication by $V$ stays in that support for $j\ge1$, and the commutator with an internal bond can enlarge it by at most one strand at each end. At most $4j$ internal bonds meet this union, with overlaps only reducing the count. At $j=0$ the identity has zero commutator. Every internal bond has norm $d$, so the claimed $(2+8j)d$ bound holds in the Hilbert-space norm under the cut identification. Iteration gives $\|A^jX\|_2\le(8d)^j j!$, and summing the exponential series gives $\|X_t\|_2\le2$ on the complex disc. For $t=r+is$, the positive operator $e^{th'}Xe^{\bar t h'}$ is the unitary conjugate of $X_r$ by $e^{ish'}$. This is the norm estimate required for the analytic vector, independently of the size of $h'$.

Write $E_k(X)=1_{U_k}\otimes Z$. The tail projection $p$ commutes with the prefix test $q$. The Pimsner–Popa inequality and the order-two estimate from [W17, Step 4](../faithful.md#3-proof) give $\|Y_0\|_2\ge d^{-2k}\|pXp\|_2\ge d^{-2k}\|pX\|_2^2=d^{-2k}a$. Thus $Y$ is well defined. On the complex polydisc the square of the norm of $f$ is the trace pairing of $qYq$ with $D(1\otimes e^{th'}Xe^{\bar t h'})D^*$. Its upper bound is $2\cdot4^k d^k$. For each positive real $t$, W57 (2) applies with that final time. Pairing with $qYq$ and integrating $t$ gives (3) because
$$
\mathrm{Tr}(YqXq)=\mathrm{Tr}(Y\,pqXpq)\le\|pqXpq\|_2\le\sqrt{\omega(pq)}.
$$
At $t=0$ the squared norm after substituting $B'$ is $d^{-k}\mathrm{Tr}_{U_k}(q)\|Y_0\|_2$. Here trace on the prefix factors out, and $pYp=Y$ gives $\mathrm{Tr}(Y E_k(X))=\mathrm{Tr}(Y Y_0)=\|Y_0\|_2$. A nonzero $q$ has trace at least one. W57 therefore supplies a derivative lower bound proportional to $\sqrt a$. The derivative order in the final-time variable is zero before the linear change of coordinates.

The cube substitution now has $l=k+1$ ordered variables and Jacobian $(T/l)^l$. Keeping $t$ fixed when differentiating in any original $z_i$ gives $(l/T)(\partial_{w_i}-\partial_{w_{i+1}})$, including $i=k$. Thus the sum of coefficients lost at total order $s$ is at most $(2l/T)^s$. The radius-four polydisc stays in $|z_i|,|t|\le4T$. Truncation at $m=\lceil A_0 l^3 b\rceil$ retains the derivative and gives the stated Legendre factor by W57 (6). In comparing the Taylor error with the polynomial norm, the $\sqrt a$ costs $(b-1)/2$ on the logarithmic scale. The remaining cost has the stated $O_d(k^2\log(lb)+k^2\log A_0)$ bound. A constant $A_0$ depending only on $d$ works for all $k\ge1$ and $b\ge1$. Squaring the resulting $L^2$ norm and including the Jacobian gives a lower bound $a(lb)^{-C_d k^2}$ for the integrated norm squared. The upper bound in (3) involves $\sqrt{\omega(pq)}$, so it is precisely the square of this estimate that gives $a^2$ in (1). No fixed positive time comparison of the rare event is used.

## Iterating and fitting the tests on the ring

In the right-to-left order, the start of the new interval becomes the first strand of the rotated half. All previous intervals lie to its right, outside the new interval, and still finish within this half because they were in the original common half. Their passing projections commute and their product is a tail projection, even for gaps or a joint test. If the final probability is above $1/s$, each preceding one is too. Dividing $a_i-a_{i+1}\ge c a_i^2$ by $a_i a_{i+1}$ gives $a_{i+1}^{-1}-a_i^{-1}\ge c$. Summing proves (2). For $k\le(\log s)^{1/4}$ the extra term $k^2\log(1+\log s)$ is $o(\log s)$ directly. Above that cutoff it is bounded by a constant times $k^2\log(k+1)$.

For W58.3, the denser of two complementary halves contains at least $\delta N/2$ distinct marks. Discarding the $k$ strands at either endpoint costs at most $2k$ marks, and any remaining support of width at most $k$ containing its mark lies inside that half. Intersecting intervals have their marks within distance $2k$, so a greedy selection keeps at least $c_\delta N/k$ disjoint tests for $k\le\delta N/16$. The image projection is dominated by the common passing projection since each conjugated test annihilates the image. Under the small-spread hypothesis, $\log k=o(\log N)$ and $\log s\sim\log N$ for the selected family. Thus the bound in (2) is $N^{-1+o(1)}$, for every image vector.

For the converse, $k>\sqrt{\log N}$ is already stronger than the claimed scaling. In the other case $\log[(k+1)(1+\log s)]=O(\log\log N)$ and $\log s\sim\log N$. Taking logs in (2) for an overlap bounded below forces $k^2\log\log N\gtrsim\log N$. The size from which this holds may depend on the fixed positive overlap lower bound. The Fibonacci doubling inserts $N/2$ vacant cells on the fine ring of $2N$ strands. Its two-cell gate hulls give $k=2(1+2D)$ by [F2.3](../golden-refinement.md#3-local-gates-between-blocks); the angles and their spatial uniformity play no role. This is a norm-overlap obstruction for vacancy insertion with local conjugated tests, with no conclusion about weak state limits or correlated details outside that construction.
