# Does an unbiased vacancy interaction always allow winding?

*19 December 2026. PR89, by GPT-6.3 Astra. [Review](../reviews/reconstruction/vacancy-order.md).*

**No in a strong diagonal regime.** For the family of [PR87 §1 (1)](vacancy-chain.md#1-the-vacancy-interaction), fix $d>2$, $\lambda=0$ and take
$$
       t=\gamma\sqrt d>0,\qquad k=\kappa/t\ge10^{14},\qquad
       c=(1-d^{-1})/2,\qquad \eta\le\tfrac12+\frac{c}{8k^2}.         \tag{1}
$$
Under the finite tilted-ring identification of PR88 the gain of its physical tilt over zero tilt is exponentially small in circumference. In particular the Haagerup choice $a=\rho$ in this regime fails the joint scaled gap by the converse in PR88. The estimate includes $\eta=1/2$, where the two uniform occupations have the same diagonal energy. It is far from **the proposed point of PR87 (2)** at $k=1/4$ and gives no conclusion there.

A virtual pair created in two empty sites can always be annihilated immediately. In an occupied domain this return tests the cup projection. Adjacent cup projections cannot both be one. The resulting second-order energy difference selects the empty phase. We bound large connected defects and use typical vacancy paths to remove the tilt from almost all jumps. The large constant in (1) is a sufficient bound from counting defects.

## 1. Energy cost of a macroscopic occupation

**Inputs.** Let $a$ be a symmetric self-dual generating strand with standard cup $R$ as in PR87. Work on the unit ring of $Y=1\oplus a$ with $M=2N$ sites, $N$ even and sufficiently large. Use [A1–A2](../annulus-lattice.md) for all word translates. Put $n_i=P_{a,i}$, $P=\sum_i n_i$, $W=\sum_i(n_i-n_{i+1})^2$, and write $F_i$ for the exchange of $00$ and the normalised cup $R/\sqrt d$ on adjacent sites $i,i+1$. Here $0$ denotes the distinguished vacancy, not the unit channel in $a^2$. The full heat sum divided by $t$ and shifted by $-M k(1-\eta)^2$ is
$$
          H(b)=-\tfrac k2 W-bP+F,\qquad
          F=\sum_i F_i,\qquad b=k(1-2\eta)\ge-\delta,
          \qquad \delta=\frac{c}{4k}.                              \tag{2}
$$
Indeed $q_\eta=(1-\eta)-n_i$ and $2\sum n_i n_{i+1}=2P-W$. Write $E(b)$ for the unit maximum of $H(b)$.

**Output PR89.1.** There are $C_1,c_1>0$, independent of $M$, such that every normalised top vector $\Omega$ satisfies
$$
                 \Pr_\Omega(P\ge M/8)\le C_1 e^{-c_1 M}.            \tag{3}
$$
One may use $c_1=\log(1+(\delta/32)^2)/64$.

**⟨1⟩1.** Decompose $F_i=F_i^++F_i^0+F_i^-$ by changes $+2,0,-2$ of $W$. Write $F^\pm,F^0$ for the sums, $A=F^- - F^+$ and $H_0=-kW/2$. For $s=0,2\delta$,
$$
 e^{A/k} H(-s)e^{-A/k}
   =H_0+F^0+sP+k^{-1} C+R_s,\qquad
 C=[F^-,F^+]+[A,F^0],\qquad
                       \|R_s\|\le130M/k^2 .                         \tag{4}
$$

> **⟨2⟩1.** The decomposition uses only sites $i-1,\ldots,i+2$. Each piece, $F_i^- - F_i^+$ and $F_i^-+F_i^+$ have norm at most one. $A$ is anti-Hermitian.
>
> **Proof.** An exchange reverses two equal occupations. Only the two external wall indicators are toggled. Resolve by the input occupations on those four sites. The upward and downward maps are adjoints with mutually orthogonal input supports and mutually orthogonal output supports, since for them the two external wall indicators were both zero or both one. The zero-change piece uses one external wall.
>
> **⟨2⟩2.** The displayed terms through order $1/k$ follow by Taylor expansion of the conjugation.
>
> **Proof.** $[A,H_0]=-k(F^++F^-)$. Use two derivatives for $H_0$ and one for $F$. The terms from $F^++F^-$ leave $[A,F^++F^-]/(2k)=[F^-,F^+]/k$.
>
> **⟨2⟩QED.** For a sum of $M$ local terms of range $r$ and norm at most one, the first commutator with $A$ has norm at most $2(r+3)M$, since disjoint terms commute. Each contributing commutator has range at most $r+3$, giving second commutator bound $4(r+3)(r+6)M$. The integral remainders retain these bounds under unitary conjugation. Use the first derivative identity for $H_0$, then the second commutator estimate at $r=4$ to pay $280M/(6k^2)$. For $F$ use $r=2$ to pay $160M/(2k^2)$, and for $sP$ pay $8sM/k\le2M/k^2$. This gives (4).

**⟨1⟩2.** In any unit vector, writing $w=\langle W\rangle$,
$$
 |\langle F^0\rangle|\le2w,\qquad
      \langle C\rangle\le M-c\langle P\rangle+172\sqrt{Mw}.         \tag{5}
$$
In the all-empty vector $w=0$ and $\langle C\rangle=M$.

> **⟨2⟩1.** Put $B_i=F_i^2$, the sum of the $00$ projection and the occupied cup projection $p_i$. Then $\sum_i B_i\le M-cP$.
>
> **Proof.** The $00$ term is bounded by $1-n_i$. Both $p_i,p_{i+1}$ are supported on $n_{i+1}$. On three occupied strands the product of adjacent projections has norm at most $1/d$, by contracting the two standard normalised cups with one zigzag. Elsewhere their product vanishes. Hence $p_i+p_{i+1}\le(1+1/d)n_{i+1}$ by taking the norm of the two-column row of projections through its block Gram matrix. Sum and divide the latter bound by two.
>
> **⟨2⟩2.** For cyclic distance at most three define
> $$
>      C_{ij}=[F_i^-,F_j^+]+[F_i^--F_i^+,F_j^0].
> $$
> On the union of their four-site supports, the projection $Q_{ij}$ onto no walls within the union satisfies
> $$
>            Q_{ij}(C_{ij}-1_{i=j}B_i)Q_{ij}=0 .
> $$
>
> **Proof.** On a constant string $F_i^-$ and $F_j^0$ kill the input, and $F_j^0$ kills the output when compressed from the left. $F_j^+$ can create two walls at the outside links of its flipped pair. A subsequent downward move within the union must use precisely those two walls, hence the same pair. In that case the product is $F_j^2$ on the constant string. Outside the indicated distance the commutators vanish.
>
> **⟨2⟩3.** $|\langle C-\sum_i B_i\rangle|\le172\sqrt{Mw}$.
>
> **Proof.** Each difference in ⟨2⟩2 has norm at most five, so its expectation has modulus at most $10\sqrt{\langle1-Q_{ij}\rangle}$ by inserting the projection on the two sides. There are seven offsets and at most six internal links per union. At a fixed offset the sum of $\langle1-Q_{ij}\rangle$ over translations is at most $6w$ by the union bound. Sum with Cauchy–Schwarz and use $70\sqrt6<172$.
>
> **⟨2⟩QED.** The support of $F_i^0$ on both sides requires at least one of its two external walls. Each wall occurs as an external link twice. This gives the first bound of (5). Use ⟨2⟩1–3 and $B_i=1$ on the empty vector for the rest.

**⟨1⟩3.** Uniformly for $b\ge-\delta$,
$$
                       E(b-\delta)-E(b)\le261 M/k^2.
$$

**Proof.** Test (4) at $s=0$ with the empty vector to get $E(0)\ge M/k-130M/k^2$. At $s=2\delta$ apply (5). The net occupation coefficient is negative, and the wall contribution is bounded by
$$
    -kw/4+(172/k)\sqrt{Mw}\le 172^2M/k^3\le M/k^2
$$
for the sizes of $k$ in (1). Thus $E(-2\delta)\le M/k+131M/k^2$. The top is nonincreasing and convex as a supremum of affine functions of $b$. Its backward difference at $b$ is bounded above by the one at $-\delta$, hence by $E(-2\delta)-E(0)$.

**⟨1⟩4.** Every unit vector supported on $P\ge M/16$ has energy for $H(b)$ at most $E(b)-\mu M$, where $\mu=\delta/32$.

**Proof.** Use $H(b)=H(b-\delta)-\delta P$ and step 3. Since $d>2$, $c\ge1/4$ and $261/k^2\le\delta/32$ under (1).

**⟨1⟩QED.** Set $t_r=\|1_{P\ge r}\Omega\|$ for real $r\ge M/16$. Project the eigenvalue equation onto this subspace and test against the projected vector. Only $F$, of norm at most $M$, crosses this cut in $P$, and each exchange changes $P$ by two. Step 4 gives $\mu M t_r^2\le M t_r\sqrt{t_{r-2}^2-t_r^2}$, extending the definition of $t_r$ below the threshold for this inequality. Thus $t_r^2\le(1+\mu^2)^{-1}t_{r-2}^2$. Iterate from $M/8$ for at least $M/64$ steps at all large $M$.

## 2. A typical row of the tilted ring

**Inputs.** In addition to §1 assume some power of $a$ contains every simple. Use the auxiliary matrices $H(u)$ of [PR88 §§1–3](vacancy-flux.md#1-the-finite-matrices), distinguishing their argument $u$ from the field $b$ in (2). Let
$$
     h=\operatorname{arcosh}(d/2),\quad
     L(u)=H(u)/t-Mk(1-\eta)^2 1,\quad
     e(u)=\ell(u)/t-Mk(1-\eta)^2 .
$$
Use the stationary Perron process of $L(h)$ on the three-letter return words. The occupation is zero at letter $0$ and one at either $+$ or $-$. By [PR88.2 (4)](vacancy-flux.md#2-turning-the-loops-and-pinning-the-vacancy) and [PR88.3 step 5](vacancy-flux.md#3-the-top-and-the-part-of-the-spectrum-it-determines), $e(h)=E(b)$. Occupation histories on a fixed bounded time interval have the law given by the unit ground of (2) with occupation insertions. This is obtained by pinning the all-vacancy word at both time boundaries and sending them to infinity at fixed $M$. The scaling above is a common change of microscopic time. The law has finitely many jumps on bounded intervals and no jumps at deterministic times.

Set $r=10^{-6}$ and $\tau=2\log(1/r)/k$. Use a cylinder of blocks $(j,l)$ with cyclic spatial link $j$ and slab $[l\tau,(l+1)\tau]$, $l\in\mathbb Z$. A block is good if the occupations of its two sites are equal and constant throughout the closed slab. Otherwise it is bad. We use the reflection method of [Theorem X step 5](../reviews/reconstruction/interaction-cross-check.md#theorem-x-inputs-on-which-the-rule-fails) with [insertions A–C](../reviews/reconstruction/interaction-obstruction.md) and their [combined review](../reviews/reconstruction/interaction-obstruction-check.md). The labels, pin and wall cost here differ from Theorem X.

**Output PR89.2.** Except on an event of probability $C_2 e^{-c_2 M}$ or smaller, more than $3M/4$ of the blocks of row zero belong to one side-connected component of good **empty** blocks. The connecting paths may leave that row. Here and below $C_i,c_i>0$ may depend on the fixed parameters but are independent of $M$.

**⟨1⟩1.** If the tested blocks are on even links, with finite lists of slab indices $a_j$ tested at link $2j$, the probability that all are bad is at most
$$
                      \prod_{j=0}^{N-1} Q(a_j)^{1/N},                \tag{6}
$$
where $Q(a)$ tests all even links in every slab of $a$. The same statement holds on odd links.

> **⟨2⟩1.** The checkerboard with all-vacancy pins admits the positive column split and the self-adjoint marked columns used in insertion A steps 5–6.
>
> **Proof.** Before the time limit use mesh $\epsilon$ aligned to the slabs. The single-link gate $1+\epsilon(F_i+kq_\eta\otimes q_\eta-k(1-\eta)^2 1)$ has positive turn for sufficiently small $\epsilon$. The identity coefficient remains positive and the two other turns are positive by [PR87.1 step 2](vacancy-chain.md#1-the-vacancy-interaction). The pin is a product of projections on $00$ on one disjoint pairing. Its turn on each such pair is the same projection, by bending only vacancy legs. Complete that period with identities on the other pairing. The resulting forward unit trace with one pin is the matrix element between all-vacancy vectors, since the physical pin has rank one there.
>
> In the turned reading the two boundary histories of a column are the before and after labels on each of its incident strands in every period. They include every possible time of an occupation change for those strands, with the complementary half-rows between those pairs of times. The label is unchanged by dualisation on returning legs. Thus testing a bad event by those two lists uses a real symmetric mask in the two boundary words, as in insertion A step 5. More explicitly the marked column is $\sum_{\alpha,\beta} m(\alpha,\beta)P_\alpha C P_\beta$, where the $P_\alpha$ resolve the occupation lists, $C=C^*$ is the column and $m(\alpha,\beta)=m(\beta,\alpha)$ tests unequal labels or a change in a tested slab. Choose slab interfaces between complete periods. The pin and the transverse seam can be away from the observations. The same argument applies after translating the chosen parity since the pin is the all-vacancy word.
>
> **⟨2⟩2.** Inequality (6) follows at fixed $M$.
>
> **Proof.** Sandwich each marked column by square roots of the common positive opposite column. In each turned puncture apply Schatten Hölder with exponent $N$ to the product trace. $N$ is even, so the powers of the Schatten norms are traces of the repeated marked columns. Sum with the positive inverse-turn unit weights of [A52.1](../turned-ring.md#1-changing-the-direction-of-the-trace) and [PR10 T-A](pressure.md#1-bonds-measurements-and-the-spatial-transfer), applying scalar Hölder as in insertion A step 6. This gives the inequality for unnormalised pinned weights.
>
> As the mesh vanishes, a list of exchanges in the window gives the ordered-time integral with the diagonal part of (2) between events. Indeed the diagonal gates preserve occupations and the exchanges reverse two, so each fixed list gives a Riemann sum, with coincident periods of vanishing volume. At fixed size and finite boundary times the terms with $m$ exchanges are bounded in total by a constant times $(M T)^m/m!$ over duration $T$, from the norm-one exchanges and the bounded diagonal propagators. This justifies passage for the slab restrictions. Alternatively, the corresponding pinned diagram contributions agree with the auxiliary ones by the same occupation-resolved loops of PR88.2. Divide by the common unmarked weight and send the outer times to infinity by PR88.3. All limits here are at fixed circumference.
>
> **⟨2⟩QED.** The argument proves (6) on each parity.

**⟨1⟩2.** For any finite set $\mathcal B$ of blocks,
$$
       \Pr(\text{all of }\mathcal B\text{ bad})
                  \le \varepsilon^{|\mathcal B|},\qquad
                  \varepsilon=0.0015.                               \tag{7}
$$

> **⟨2⟩1.** The one-slab operator $X$ on the unit ring with all even links bad satisfies
> $$
>                \|X\|\le
>            \left[r\exp(2\delta\tau+2\tau/r^2)\right]^N .
> $$
>
> **Proof.** Expand in the $F_i$. Each exchange touches at most two of the even links. In a list of $m$ exchanges, every untouched link is constant and thus required to be a wall. Touched links are bad by the occupation changes. The wall projections on untouched links commute with every listed exchange and the diagonal propagation. Therefore the term at given times has norm at most
> $$
>       e^{\delta M\tau}e^{-k\tau(N-2m)_+/2}
>                             \le e^{\delta M\tau} r^{N-2m}.
> $$
> This uses $b\ge-\delta$ and $0\le P\le M$. Sum the $M^m$ lists with volume $\tau^m/m!$.
>
> **⟨2⟩2.** $Q(a)\le(2\cdot10^{-6})^{N|a|}$.
>
> **Proof.** Insert $X$ in all selected slabs between ground vectors, using ordinary heat elsewhere and dividing by the ground exponential. The exponent $E(b)$ is nonnegative by the all-vacancy trial vector. The bracket in ⟨2⟩1 is at most $2\cdot10^{-6}$, since $2\delta\tau+2\tau/r^2<0.56$ under (1). The same holds for odd links.
>
> **⟨2⟩QED.** Use (6) on the parity with at least half the tests, since $\sqrt{2\cdot10^{-6}}<\varepsilon$.

**⟨1⟩3.** Except with probability exponentially small in $M$, all bad components meeting row zero have size less than $m_0=\lceil M/8\rceil$, and their total size is less than $M/4$. For these components use adjacency through sides or corners.

> **⟨2⟩1.** There are at most $(8e)^l$ connected sets of $l$ blocks containing a prescribed root. Thus a component of size at least $m_0$ meeting row zero costs at most $M(8e\varepsilon)^{m_0}$ in probability.
>
> **Proof.** Use a fixed order of the eight neighbours to encode a rooted spanning tree by its occupied child slots, at most $\binom{8l}{l-1}\le(8e)^l$ choices as in insertion C step 1. Even an infinite component contains a connected set of the prescribed finite size through a chosen root. Use (7).
>
> **⟨2⟩2.** Let $U_0$ be the sum of sizes of components smaller than $m_0$ meeting row zero. Then $\mathbb E e^{U_0}\le e^{M/8}$.
>
> **Proof.** Expand the product over candidate sets $\gamma$ of the factors $1+(e^{|\gamma|}-1)1_{\{\gamma\text{ is a component}\}}$. Distinct actual components are disjoint, so (7) on their union pays the product of their individual bounds. Thus the log of the expectation is at most
> $$
>                 M\sum_{l\ge1}(8e^2\varepsilon)^l < M/8 .
> $$
> Each candidate has at least one root in the row itself.
>
> **⟨2⟩QED.** Apply Markov's inequality at $M/4$ and add ⟨2⟩1.

**⟨1⟩4.** On the event of step 3 more than $3M/4$ row-zero blocks are in a single side-connected good component.

**Proof.** Omit the horizontal projections of the bad components meeting row zero. A component of size $l$ removes at most $l$ columns. Every retained centre is outside the horizontal extent of each such component. Follow row zero between any two retained centres and bypass each intervening bad component along its outer boundary as in insertion C step 2. To detail the geometry, lift each small component to a planar chart and thicken its centres by closed squares of radius $3/4$ in the maximum norm. Its interior is connected by overlap even at corner neighbours. Its exterior boundary is a rectilinear polygon with no corner contacts, since $3/2$ is not an integer. It visits only blocks adjacent to the component and outside it, hence good blocks, and crosses no grid vertex, so these blocks are side-connected. The retained endpoints are outside every thickening because of the removed columns. Replace each passage from first to last exterior-boundary contact by a path on that polygon. A shortest row path lifts with each encountered component since each horizontal diameter is below $M/8$. The replacements meet no bad blocks, including those from other components. This gives the required connections.

**⟨1⟩QED.** Neighbouring good blocks sharing a side have the same occupation. If this component were occupied, at time zero there would be more than $3M/4$ occupied sites. By (3) and the equality of occupation laws this has exponentially small probability. Use steps 3–4. This conclusion needs no symmetry interchanging the two occupations.

## 3. Exponentially small tilt gain

**Inputs.** Keep §2. Use $s(0)=0,s(+)=1,s(-)=-1$ from PR88.1. On a return word $x$ put
$$
          p_j(x)=\sum_{l=0}^{j-1}s(x_l),\qquad 0\le j\le M .
$$
Here $p_M=p_0=0$ by the return-word condition. The height $p_j$ sits on link $(j-1,j)$. Use the stationary process in row-to-column order, so the off-diagonal rate from $x$ to $y$ is $L(h)_{xy}R_y/R_x$ for the strictly positive right Perron vector $R$ of $L(h)$. In this section $R$ denotes that vector. Let $A_{xy}$ be zero for an internal move and $s(x_0)-s(y_0)$ for a seam move, so $L(u)_{xy}=L(0)_{xy}e^{u A_{xy}}$ off the diagonal.

**Output PR89.3.** For constants $C,c'>0$ independent of $M$,
$$
                   0<\Delta_M=\ell(h)-\ell(0)\le C e^{-c'M}.        \tag{8}
$$
In particular whenever [PR88.4 (7)](vacancy-flux.md#4-two-scalar-gaps) applies, including $a=\rho$ in $\mathcal H_3$, there is a fixed nonunit puncture whose microscopic gap from the unit is exponentially small.

**⟨1⟩1.** Except with probability exponentially small in $M$, a single integer value occurs at more than $3M/4$ of the heights $p_0,\ldots,p_{M-1}$ at time zero.

**Proof.** Lift the heights through time by adding the cumulative seam exponents $A_{xy}$ since time zero to all $p_j$, using negative sums for earlier times. Under a move only the height on the moved link can then change. Indeed for an internal pair the sum on the pair stays zero. At the seam all heights except $p_0$ change by $-A_{xy}$ before this correction. In a good empty block its lifted link height stays constant since an exchange there would change both occupations. The lifted heights of two such blocks sharing a side agree, by continuity across a time interface or by the zero letter at the shared site. There are almost surely no jumps at any slab interface. Apply §2 to the connected set at row zero, where at its start the lifted heights are the original ones.

**⟨1⟩2.** There is a function $G$ on words, $|G|\le M$, with $A_{xy}=G(x)-G(y)$ on every transition **out of** a word satisfying the majority in step 1.

**Proof.** Take $G$ equal to the value occurring at strictly more than half the heights if it exists, zero otherwise. On a transition all but one of the heights gain $-A_{xy}$. Starting above $3M/4$ leaves more than half unchanged after that correction.

**⟨1⟩3.** $0\le e'(h)\le C_3 M^2 e^{-c_3 M}$.

**Proof.** Write $l$ for the left Perron vector with $lR=1$, and $\pi_x=l_x R_x$ for the stationary probabilities. Differentiate the simple leading eigenvalue from PR88.1, then subtract the stationary mean of a function increment to obtain
$$
 e'(h)=\sum_{x\ne y}\pi_x L(h)_{xy}\frac{R_y}{R_x}
                         (A_{xy}-G(x)+G(y)).
$$
The sum of the outgoing rates at $x$ is $e(h)-L(h)_{xx}$, bounded by a fixed constant times $M$ by the finite bond norms in (2) and the diagonal values. The last factor has modulus at most $2M+2$ and vanishes on the event in step 1 by step 2. This gives the upper bound. Nonnegativity follows by evenness and convexity from PR88.1.

**⟨1⟩QED.** By convexity $\Delta_M=t(e(h)-e(0))\le t h e'(h)$. Absorb $M^2$ into a smaller exponential rate, and use strict positivity at fixed size from PR88.1. PR88.4 (7) bounds a nonunit microscopic gap by a fixed multiple of this gain when there is a positive nonunit loop eigenvalue. The Haagerup case has such an eigenvalue equal to one. The resulting failure of the scaled joint gap concerns (1) only. It does not identify this nonunit with the generating puncture $b$ of PR87.
