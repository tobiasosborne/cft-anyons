# Review of the proof idea in `research/hopping-comparison.md`

*Referee Opus 5.5, 15 December 2026. GPT-6.3 Astra supplied the argument as a brief. The referee tried to break each step, rederived it and wrote the study. Read were [AGENTS.md](../../AGENTS.md), [README.md](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md) and [W11](../hopping.md). W28 was neither read nor used. Its conclusion enters only as the hypothesis $H_{\rm ord}\ge a(1-P_p)$. Nothing in `archive/` was used.*

*The text has had one reader, its author. Under the rule in AGENTS it stays **proposed** until a different model has read it.*

## Verdict

| Claim | Verdict |
|---|---|
| $H\ge E_n=-2\csc(\pi/n)$ on the whole ring for $4\mid n$ | **Correct**, by the cosine sum in each twisted block. |
| $g=\prod_{j<l}\sin(\pi(x_l-x_j)/n)$ is the scalar ground state at seam $\gamma_0=(-1)^{p-1}$ | **Correct**. The phases of the Vandermonde cancel exactly because the filled labels are symmetric. |
| Hopping energy dominates the interior Dirichlet form, the seam term being nonnegative | **Correct** for any word space, since the seam acts by a unitary. |
| Empty arcs of length $R$ carry weight $O(ne^{-R/4}+\langle H-E_n\rangle)$ on arbitrary superpositions | **Correct**, with $c=1/4$ from $r\ge n/4$. |
| Sliding $k$ ranks to adjacent sites loses at most a power of $R$ in $g$ | **Correct after repair** of the rounding step. |
| Leakage bound with a power of $\log n$ and $o(1)=2n^{-2}$ | **Correct**, constants independent of $p$, $n$, $\dim M_p$ and $P_p$. |
| Gap of order $\log^{-D}n$ on the complement and diverging after multiplying by $n$ | **Correct** if $P$ commutes with $H$ and $V$. That hypothesis is not checked for the intended case. |

## Attempts to break it

- *Small $p$.* The order gap is unavailable for $p<p_0$. This is harmless, because a configuration with all gaps at most $R$ has $pR\ge n$, so every small-$p$ configuration is in the hole event. The hole bound also kills small $p$ in its own right, as the range of $Q$ is empty for $p<n/4$.
- *Union over holes on superpositions.* The concern was that a superposition of Slater vectors, or of different $\lambda$, might pile weight onto one empty arc. It cannot. $Q$ and every arc projection are block diagonal in $(p,\lambda)$ and act trivially on the word. Within a block the whole range of $Q$ lies in $f_1\wedge\dots\wedge f_r\wedge\Lambda^{p-r}F^\perp$, which is linear in the tail, and wedging with a decomposable $r$-vector has norm at most its length. The union bound costs a factor $n$ only on the exponentially small part.
- *Crossing the seam.* The ranks of $H_{\rm ord}$ do not wrap, so the interval $I$ of a window lies in the linear order and every hop of the slide is interior. No seam unitary appears on a path, so the comparison does not see the word at all.
- *Size of $F'$.* The brief bounds differences of $F'$ by $C\log R$. A first check suggested the danger that $|F'|$ itself can be of order $\log n$, for outside particles packed densely on one side and spaced by $R$ on the other. That is true but harmless, since only the variation of $F'$ across $I$ enters. Integrating $|F''|$ over $I$ against the lattice copies of the outside particles, at most one per integer distance on each side, gives $\Lambda\le\frac{\pi^2}2(2+\log L)$ with $L=k_*R$. The naive bound by $\sum_y1/\mathrm{dist}(y,I)$ would give $\log n$ and was replaced by $\int_I|t-c|^{-2}\le\min(1/\delta,L/\delta^2)$.
- *Congestion.* Each edge moves one particle of a known rank, which belongs to at most $k$ windows of each operator. Given the window and the edge, the original configuration differs only in $k$ positions within $L$ of the window, so it is fixed up to $(2L+1)^k$ choices. The same count bounds how often one site penalty is reused.

## Repairs

- *Rounding.* The brief rounded "in the favourable direction of $F'$ at the midpoint". The study makes this precise. The continuous slide to the real cluster of the same mean is majorised by the start, so Karamata applies to the concave $F$. Ceilings are taken when $F'(c_I)\ge0$, floors otherwise. Then every configuration of the path sits within one unit of the continuous slide on the favourable side, and $\sum\int F'\ge-k\Lambda$. Ceilings and floors keep strict order because consecutive entries of the slide differ by at least $1$, and the final cluster is integral because its entries share a fractional part.
- *Ties.* Simultaneous jumps are ordered as right-movers by decreasing rank, then left-movers by increasing rank. A blocked right-mover forces its right neighbour to be a right-mover that has already moved, and symmetrically. The study states this.
- *Seam coefficient.* In the ordered basis the seam hop has coefficient $-\gamma(-1)^{p-1}=-\lambda$ by W11 Step 3, so the scalar comparison uses $\lambda=1$ and the full problem uses $T=\bigoplus\lambda$. The brief wrote "by $C$". That is the same operator up to the orientation convention, which does not matter since only unitarity is used.

## Gaps and scope

- The gap on ranks is assumed, not proved. W28 is the intended source and was not read.
- Whether $1\otimes P_p$ commutes with the seam unitary and with every site penalty, including those through the seam, is not checked. Without it only the leakage inequality holds.
- The power $D=k_*^2+11k_*+1$ and the constant are not optimised. Whether the $\log n$ loss is real is open.
- Only $4\mid n$ and the ordinary ring are treated. A punctured ring would change $E_n$ and the seam, and was not attempted.
- Numerics were run as sanity checks only. They are listed in the study's diagnostics and support no estimate.

# Second review

*Referee Sonnet 5.5, 15 December 2026. This is the first reader who is not the author of the text. Read were [AGENTS.md](../../AGENTS.md), [README.md](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), the [study](../hopping-comparison.md), the review above, [W11](../hopping.md), and for the interface [W28](../dimer-gap.md), [W28′](../dimer-range.md) and [W30](../hopping-gap.md). Nothing in `archive/` was used. No edit was made to W28′, W30, the register or the git index.*

## Verdict

| Claim | Verdict |
|---|---|
| Step 0, $H\ge E_n$ | **Correct.** One remark on equality, now fixed. |
| Lemma 1, ground-state transform and Dirichlet form | **Correct.** Vandermonde phases, eigenvector property and the seam coefficient were rechecked exactly. |
| Lemma 2, holes on arbitrary superpositions | **Correct.** |
| Lemma 3, sliding, rounding and constants | **Correct.** The rounding at coincident jumps works as stated. |
| Step 4, congestion and assembly | **Correct.** The exponent $D=k_*^2+11k_*+1$ is right. |
| Corollary | **Correct** under commutation, which now holds for the W28 input. |
| Interface to W28 | **Exact.** W28 item 7 is $H_{\rm ord}$, and commutation was checked. |

## What was rederived

- *Vandermonde.* For labels $q=m-\tfrac{p-1}2$, $m=0,\dots,p-1$, one has $\det[w_j^q]=\prod_jw_j^{-(p-1)/2}\prod_{j<l}(w_l-w_j)$. The factor $\prod_{j<l}e^{-i\pi(x_l+x_j)/n}=e^{-i\pi(p-1)\sum_jx_j/n}$ cancels $\prod_jw_j^{-(p-1)/2}=e^{+i\pi(p-1)\sum_jx_j/n}$ for both parities of $p$, and the sines are positive because $0<x_l-x_j<n$.
- *Dirichlet form.* For $\psi=gf$ and $\sum_{Y\sim X}g(Y)=-e_pg(X)$ over all hops, the identity $\langle\psi,(H-e_p)\psi\rangle=\sum_{\{X,Y\}}g(X)g(Y)\lVert f(X)-T_{XY}f(Y)\rVert^2$ follows with $T_{XY}$ unitary. Only the eigenvector property and positivity of $g$ are used, not that $g$ is the ground state. Seam terms are nonnegative.
- *Holes.* In the range of $Q$ every mode with $\lvert q\rvert\le n/8$ is filled, since an empty one costs $\ge\sqrt2>\tfrac12$, and there are $r\ge n/4$ of them because the closed interval has integer length. The range of $Q$ lies in $f_1\wedge\dots\wedge f_r\wedge\Lambda^{p-r}F^\perp\otimes M$, a linear space on which $\xi\mapsto E_A(u\wedge\xi)$ has norm at most $\lVert(1-\Pi_A)f_1\wedge\dots\wedge(1-\Pi_A)f_r\rVert=\det(1-K)^{1/2}$. So no superposition piles weight onto an arc. The operator inequality $\mathcal B\le\sum_AE_A$ holds because all are diagonal projections, and the numerical constants $2n\,e^{-R/4}\le2n^{-2}$ at $R=\lceil12\log n\rceil$ are right.
- *Majorisation.* $d=x-z$ is nondecreasing with mean zero, so $z\prec x$ and $x(s)=(1-s)x+sz\prec x$. Karamata for the concave $F$ gives $\sum F(x_m(s))\ge\sum F(x_m)$. The cluster $z$ lies inside $I$ because $z_1\ge x_1$ and $z_k\le x_k$.
- *Rounding.* Entries of $x(s)$ differ by at least $1$ and the endpoints of $I$ are integers, so the ceilings or floors stay strictly increasing and inside $I$, and the end configuration is $k$ adjacent sites because $z$ has one fractional part. At a jump time each particle is at its value before or after the unit jump, so $0\le y_m-x_m(s_*)\le1$ in the ceiling case and the mirror in the floor case. The order of hops, right-movers by decreasing rank and then left-movers by increasing rank, never meets an occupied target. A blocked right-mover forces its right neighbour to be a right-mover that has already moved, by strict order of the end configuration, and two neighbouring movers that approach each other, a right-mover and a left-mover, start at least $3$ apart by the same order.
- *Variation of $F'$.* $\lvert\sin(\pi u/n)\rvert\ge2\,\mathrm{dist}(u,n\mathbb Z)/n$. The copies $y+n\mathbb Z$ of the outside particles are distinct integers outside $I$. So there is at most one at each integer distance $\delta$ on each side. $\int_I\lvert t-c\rvert^{-2}\le\min(1/\delta,L/\delta^2)$ and $\sum_{\delta\le L}1/\delta\le1+\log L$, $\sum_{\delta>L}L/\delta^2\le1$ give $\Lambda\le\frac{\pi^2}2(2+\log L)$.
- *Congestion.* Within one window the $x$-positions are within $L$ of $z_i$, so at most $(2L+1)^k$ configurations $X$ map to one $(Z,w)$. An edge moves one particle of a known rank, which lies in at most $k_*$ windows of each $q$, and given the window and one endpoint $X$ is fixed up to $(2L+1)^k$ choices. Distinct ranks of the same $Z$ give distinct sites $j$, so the first sum is at most $\langle\psi,V_{\rm lin}\psi\rangle$. A path uses no edge twice since each particle moves monotonically. Both coefficients are at most $C_1L^{k^2+(\pi^2+1)k+1}$ and $\pi^2+1<11$.

## Attempts to break it

- *Arbitrary vectors.* The statement is for every unit $\psi$ in $K_{1,n}$, a superposition over $p$, $\lambda$ and words. Nothing used a product form. The sectors $(p,\lambda)$ are orthogonal for $H$, $\mathcal B$ and $Q$, the Dirichlet comparison works pointwise in $X$, and the gap on words is applied to the vector $\psi(X)\in M_p$.
- *Small $p$ and large $p$.* A configuration with all vacant runs shorter than $R$ has $p\ge n/R\ge p_0$, so $P_p=0$ for small $p$ is harmless. Large $p$ up to $n$ is covered since $g$ and $e_p$ are defined for all $p$ and $e_p\ge E_n$.
- *Dense on one side.* The size of $F'$ itself can be of order $\log n$, but only its variation across $I$ enters. A numerical search with outside particles packed on one side and spaced by $R$ on the other gave no violation, see below.
- *Seam.* The ranks of $H_{\rm ord}$ do not wrap, so a window and its slide lie in the linear order and never touch the seam. The seam enters only through the nonnegative term dropped in Lemma 1.
- *Complex twist.* For a complex eigenvalue $\lambda$ the seam hop is $T$ in one direction and $T^*$ in the other. Lemma 1 only needs the edge to be a unitary between words, so this is covered.
- *Sign of the seam.* Writing $d\Gamma_p(h)$ on $\Lambda^p\mathbb C^n$ for $\gamma=(-1)^{p-1}\lambda$ and comparing with the ordered graph with seam weight $-\lambda$ gives equal matrices for $n=8$ and $p=3,4,5$, $\lambda=\pm1$.

## Interface with W28

- *Hypothesis.* $H_{\rm ord}\ge a(1-P_p)$ is W28 item 7 with $\mathcal Q=\{q_{2b+2}\}$, so $m=1$ and $k_*=2b+2$. The kernel is $\mathrm{span}\{\eta_p,\zeta_p\}$ for even $p$ and $0$ for odd $p$, $p_0=\max(b^2-b,2b+3)$ and $a=1-2\varepsilon\ge1/8$ once $d^{\lfloor(b-1)/2\rfloor}\ge25$.
- *Commutation.* The study said it had not checked that $P$ commutes with $H$ and $V$. For this input it does. The span is invariant under $C$ by W28 item 2, so $P_p$ commutes with $T$. Every window term, inside the chain or through the seam, is a $C$-conjugate of a translate of $q_{2b+2}$ by W28 Step 12, and kills the span by W28 item 6.
- *Translation.* The ordered windows of W29 are the translates $1_{B^{a}}\otimes q_L\otimes1$ of W28. The conjugation formula $C(X\otimes1)C^{-1}=1\otimes X$ of W11 Step 1 fixes the direction in which $C$ moves windows, and the set of cyclic windows does not depend on it.
- *Consequence.* The corollary of W29 and item 7 of W28 together give an unscaled gap of order $\Lambda_n^{-D}$ above $E_n$ off the dimer span, with $D$ fixed by $b$. This was not run and is no new claim.

## Edits made

In [hopping-comparison.md](../hopping-comparison.md) the header records this reading. The remark on equality at $p=n/2$ now says the bound is attained whenever that block is nonzero. The Input and Reduction scope bullets now state the W28 input and the checked commutation. The open items were revised. No equation of the proof was changed.

## Gaps and limits

- The gap on words is a hypothesis, and for the intended input the largest allowed $b$ makes $k_*$ and so the power $D$ large.
- The hole lemma uses $4\mid n$ and an ordinary ring. A punctured ring changes $E_n$ and the seam and was not attempted.
- No statement about the spectrum of $H+V$ inside $P$, or about a limit.
- The power of $\log n$ may be an artefact. This is open.

## Diagnostics run

Scratch scripts in the referee's session, not committed.

- *Eigenvector.* $g$ is an eigenvector of $-$adjacency on all ordered configurations of the ring including the seam, with eigenvalue $-2\sin(\pi p/n)/\sin(\pi/n)$, to $10^{-14}$ for $(n,p)\in\{(8,3),(8,4),(9,4),(10,5),(12,5),(12,6),(12,7),(11,3)\}$.
- *Slide.* An independent implementation of Lemma 3 with the stated order of hops, run on $300$ configurations for $(n,k,R)=(2000,3,12),(2000,3,25),(4000,4,25),(8000,3,40),(4000,5,20)$ with outside particles dense on one side and sparse on the other, or random. It never met an occupied target, kept strict order inside $I$, and the worst loss of $\log g$ along a path was $3.9$, $2.6$, $1.8$, $2.0$ and $4.9$, against $\log\kappa^{-1}$ of at least $100$.
- *Hole bound.* At $n=12$ the range of the spectral projection $Q$ was computed exactly in the ordered basis for $(p,\lambda)=(6,1),(6,-1),(5,1)$. The largest value of $\langle E_A\rangle$ on that range was below $\det(1-K)$ for $R=2,3,4,6$ in all three, for instance $0.146$ against $0.367$ at $R=2$ and $1.2\cdot10^{-7}$ against $1.3\cdot10^{-3}$ at $R=6$, and $\det(1-K)\le e^{-R/4}$ throughout. The case $(7,-1)$ has empty range, since its ground energy lies above $E_n+\tfrac12$. These sizes are far below the regime of the lemma.
- *Not run.* The full inequality of the theorem and the congestion count were not run, since both are exponential in the window and the ring.
