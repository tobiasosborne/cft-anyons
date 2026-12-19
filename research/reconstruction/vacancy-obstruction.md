# Does the prescribed vacancy chain have a uniform joint gap?

*19 December 2026. PR90, by Sol. Proposed.*

On one untwisted pointed category, every minimum allowed by the vacancy site rule has the same large dimension. For the prescribed bond, a sign seam can affect the trace only through spatially winding occupied loops. Their weights give an exponentially small scaled excitation energy in a fixed nonunit puncture.

## 1. Statement and forced site

**Inputs.** Let $r=2^{32}$, $G=\mathbb F_2^r$ and $\mathcal C=\mathrm{Vec}_G$ with trivial associator and canonical real cups. Use the selection rule of [PR87.1 step 1](vacancy-chain.md#1-the-vacancy-interaction) as the specification of the choice: require symmetric self-duality of $a$, $d_a>2$ and some power of $a$ containing every simple. Test with at most two copies of each nonunit simple and one of the ordinary unit. Prefer multiplicity-free $Y=1\oplus a$ and then minimise $d_a$. On $M$ sites, a sufficiently large multiple of four, use the actual heat bond of [PR87 (1)–(2)](vacancy-chain.md#1-the-vacancy-interaction), namely
$$
 \mathsf T=\gamma(iR^*+Ri^*)+\tfrac14 q\otimes q,
 \qquad \gamma=d_a^{-1/2},\quad q=P-\tfrac12,
$$
where $P$ projects onto the marked vacancy, $i$ is the two-vacancy inclusion and $R$ is the symmetric standard occupied cup. Use [A1–A2](../annulus-lattice.md) for all seam translations. Write $L_{1,M}$ for the periodic unit generator, $\Lambda_M$ for its top, and $L_{p,M}$ for the same bond on a puncture $p$. Keep the $M$ scale of PR87.

**Output PR90.** Every minimiser has $d_a=r+1$. For any fixed nontrivial character $\chi$ of $G$, the central label $p=(1,\chi)$ satisfies
$$
 0\le M\bigl(\Lambda_M-\max\operatorname{spec} L_{p,M}\bigr)
 \le M\bigl(M\log(d_a+1)+\log 2\bigr)2^{-M}                        \tag{1}
$$
for all sufficiently large $M$ on the schedule. The uniform joint gap in [PR1 input 1](principle.md#2-a-criterion-for-any-unitary-input) fails for this concrete choice, without a heat hypothesis.

**⟨1⟩1.** Every minimum under the site rule has dimension $r+1$ and multiplicity-free $Y$.

> **⟨2⟩1.** A support of size at most $r$ cannot have a full-support power.
>
> **Proof.** It either fails to span $G$, or it consists of $r$ independent vectors. In the latter case the functional sending all these basis vectors to one has value $k\bmod 2$ on the whole support of the $k$th power. In either case that support is a proper subset of $G$.
>
> **⟨2⟩2.** There is an admissible support of size $r+1$ without the ordinary unit.
>
> **Proof.** Take a basis $e_1,\ldots,e_r$ and also $e_1+e_2$. Any group element is a sum of at most $r$ basis vectors. The zero sum of the three letters $e_1,e_2,e_1+e_2$ adjusts the parity of that length. Then pairs of one repeated letter adjust to any common length at least $r+3$. The cup is real and symmetric since the labels are all self-dual.
>
> **⟨2⟩QED.** The preference is attainable by ⟨2⟩2. The lower bound of ⟨2⟩1 then gives the minimum dimension, since every simple has dimension one.

**⟨1⟩2.** In the word basis let $0$ denote vacancy and let $\alpha=1,\ldots,d$ denote the selected occupied labels, where $d=d_a=r+1$. The off-diagonal entries of the untwisted bond are precisely $00\leftrightarrow\alpha\alpha$, each of amplitude $\gamma=1/\sqrt d$. The diagonal is $+1/16$ for equal vacancy marks and $-1/16$ for unequal marks. At the $p$ seam the off-diagonal entries acquire $\chi(\alpha)\in\{1,-1\}$.

**Proof.** The cup is $R=\sum_{\alpha=1}^d|\alpha\alpha\rangle$ in the strict fiber basis, and $q$ is $1/2$ on vacancy and $-1/2$ on occupation. A1–A2 conjugate the wrapped bond by the character on one site. Both punctures act on the identical grade-zero word space. The character is nontrivial on some selected label since the support spans $G$.

## 2. A pinned-occupation energy cost

**Inputs.** Fix any minimum from §1 and write $K=Y^{\otimes M}$ as a plain spin Hilbert space, with $K_0$ its grade-zero word space, and $L$ for the periodic spin generator. Write $P(W)$ for the projection fixing each site of $W$ to a specified occupied color. Its color choices may vary with the particular projection being used. Use the reviewed positive-turn estimate [PR10 T-A](pressure.md#1-bonds-measurements-and-the-spatial-transfer), the turn [A24 §1](../turned-strip.md#1-the-cut) and the literal spin trace turn [A52.1](../turned-ring.md#1-changing-the-direction-of-the-trace) in the category of finite-dimensional Hilbert spaces.

**Output.** The full spin top is $\Lambda_M$ and $\max\operatorname{spec}L_{p,M}\le\Lambda_M$. Put $\kappa_*=13/32$. On $P(W)K$,
$$
 P(W) L P(W)\le (\Lambda_M-\kappa_* |W|)P(W).                       \tag{2}
$$
The same bound holds on $P(W)K_0$.

**⟨1⟩1.** The assumptions of PR10 T-A apply to the actual sum in every puncture after grouping sites in pairs.

> **⟨2⟩1.** For $q_\eta=P-\eta$, $u=i+R$, $v_\eta=(1\otimes q_\eta)u$, the spin and categorical turns of $\mathsf T_\eta=\gamma(iR^*+Ri^*)+q_\eta\otimes q_\eta/4$ are
> $$
> S(\mathsf T_\eta)=\gamma(P\otimes(1-P)+(1-P)\otimes P)+v_\eta v_\eta^*/4.
> $$
>
> **Proof.** This is the matrix index reshuffle of A24 with the real cup. Each term $|00\rangle\langle\alpha\alpha|$ and its adjoint turns into a diagonal projection on one of the two opposite vacancy-mark pairs. The diagonal $q_\eta\otimes q_\eta$ turns into the rank-one term as $q_\eta$ equals its transpose. These matrices implement the categorical turn since all chosen grade cups are real and the associator is trivial.
>
> **⟨2⟩2.** At $\eta_c=1/(1+d)$, $S(\mathsf T_{\eta_c})\ge0$ and $S(\mathsf T_{\eta_c})u=0$.
>
> **Proof.** The cup lies on equal-mark pairs and $\langle u,v_{\eta_c}\rangle=\operatorname{Tr}_Y(P-\eta_c)=0$.
>
> **⟨2⟩QED.** Take internal bond $A=\mathsf T_{\eta_c}$ and crossing bond $B=2\mathsf T-A$. Then $S(B)$ is Hermitian by ⟨2⟩1. The difference $\mathsf T-A$ is a one-site term on each endpoint plus a scalar, so its sums over the internal and crossing disjoint pairings coincide. The equality holds including the seam by A1, since the one-site operators are morphisms. Thus the grouped sum is the actual sum. The paired site $Y^2$ generates because $1\subset Y$ and $Y$ generates. There are $M/2$ even grouped cells. This checks PR10 (R) and the size and generation hypotheses.

**⟨1⟩2.** The full spin top and the common subtraction have the claimed values.

**Proof.** Every grade $a_0\in G$ has a central version $(a_0,1)$ with trivial character. Its ring generator is the periodic spin generator on the grade-$a_0$ space by A1–A2. These grade spaces sum to $K$. By PR10 T-A and ⟨1⟩1 the unit top is the common top and bounds the top in $p$ as well.

**⟨1⟩3.** For an arbitrary periodic pattern $x_i\in\{0,1\}$ multiplying just the exchange on fine link $i$, the full spin top divided by $M$ is bounded above by the mean, over $i$, of the top densities of the rings with alternating pattern $x_i,x_{i+1}$.

> **⟨2⟩1.** The rotated checkerboard at positive time and fixed fine mesh is a trace of a product of $M$ positive columns $C_i$, with $C_i$ depending on $x_i$ and its parity.
>
> **Proof.** Apply A52.1 to the ordinary spin checkerboard as in PR10 T-A steps 1–2. The two orientations of the disjoint pair layers alternate. By ⟨1⟩1 substep ⟨2⟩1 the turn of each bond with multiplied exchange is positive, as is the turn of the identity. Thus the column layers are positive. This full-spin rotation does not require the turn to kill the cup.
>
> **⟨2⟩2.** At the mesh the trace is at most
> $$
> \prod_{i=0}^{M-1}\Big(\operatorname{Tr}[(C_{i+1}^{1/2}C_i C_{i+1}^{1/2})^{M/2}]\Big)^{1/M}.
> $$
>
> **Proof.** Replace the cyclic product by the cycle of factors $C_i^{1/2}C_{i+1}^{1/2}$ under the trace. Apply trace Hölder with exponent $M$ and compute their Schatten powers. Each resulting trace alternates the specified neighbouring columns with their actual parity supports.
>
> **⟨2⟩QED.** Undo the turn in the full spin trace. Take the mesh limit at fixed time by the checkerboard product formula, as in PR10 T-A step 1. Take logarithms, divide by the microscopic time and let it go to infinity at the fixed ring size. This gives the stated top comparison.

**⟨1⟩4.** The full-bond density obeys $\Lambda_M/M\ge17/32$. The alternating missing/present density is at most $9/16$. The all-missing density is at most $1/16$.

**Proof.** In a product of disjoint dimers with normalized vector $(i+d^{-1/2}R)/\sqrt2$ on each dimer, the internal contribution is $1+1/16$ per dimer. A crossing exchange flips exactly one vacancy mark in each adjacent dimer, orthogonal to the input. The crossing diagonal expectation is zero since each endpoint has equal vacancy and occupied probabilities. This gives the first bound. Each present bond has upper bound $1+1/16$, and each missing bond has upper bound $1/16$, giving the other two bounds.

**⟨1⟩5.** The compression bound (2) holds.

**Proof.** If link $i$ is incident to $W$, its exchange compression is zero since every such exchange changes the vacancy mark at the pinned site. Thus the compression equals that of the pattern omitting all links incident to $W$. Every pinned site supplies a distinct pair of adjacent omitted links. The omitted link set is a union of $|W|$ adjacent-link pairs on the circle, so there are at most $2|W|$ mixed adjacent pairs, by counting the two ends of each connected run (and zero mixed pairs for full coverage). In the comparison of ⟨1⟩3, each missing/missing pair saves at least $15/32$ relative to $\Lambda_M/M$ by ⟨1⟩4, and each mixed pair can lose at most $1/32$. Hence the marked pattern costs at least $(15/32-2/32)|W|$. Compressing it cannot increase its top. A further compression to $K_0$ preserves the bound.

**⟨1⟩QED.** Combine ⟨1⟩2 and ⟨1⟩5.

## 3. Winding trace comparison and split

**Inputs.** Keep §§1–2 and use their common subtraction. On $K_0$ put
$$
 Z(t)=\operatorname{Tr}_{K_0} e^{t(L_{1,M}-\Lambda_M)},\qquad
 Z_\chi(t)=\operatorname{Tr}_{K_0} e^{t(L_{p,M}-\Lambda_M)}.
$$
For $0<z_*<1$ put $c_*=z_*\kappa_*$ and $u_*=4\gamma/c_*$.

**Output.** If $u_*<1$, for a constant $C$ depending only on the fixed site and $z_*$,
$$
 |Z(t)-Z_\chi(t)|\le C M t\,u_*^M Z((1-z_*)t)                     \tag{3}
$$
for every $t>0$. This gives (1).

**⟨1⟩1.** The trace difference is bounded by twice the untwisted weight of histories carrying an occupied loop with odd spatial winding.

> **⟨2⟩1.** The chronological Duhamel expansion at fixed $M,t$ gives nonnegative configuration histories for $Z(t)$ and the same histories multiplied by seam signs for $Z_\chi(t)$.
>
> **Proof.** Expand about the diagonal bond sum. An exchange insertion is a birth $00\to\alpha\alpha$ or a death $\alpha\alpha\to00$ at a chosen fine bond, with matrix entry $\gamma$. The diagonal evolution is positive entrywise. Each exchange, including the seam exchange, preserves the total grade, so the trace over $K_0$ enforces periodic temporal closure in the same word basis. The twisted trace uses exactly the entries of §1 ⟨1⟩2. The finite matrix expansions are absolutely convergent at each fixed $M,t$.
>
> **⟨2⟩2.** An occupied history decomposes into colored loops on the space-time torus, and the total twisted sign is the product over loops of $\chi(\alpha)^{w_x}$ for their color $\alpha$ and spatial winding $w_x$.
>
> **Proof.** Follow a fixed site's occupied vertical line between successive exchanges. At a birth or death join the two occupied lines with a horizontal crossing of that fine bond. There are exactly two incidences at each end of a horizontal segment, so the connected components are loops. No occupied line changes color, and both ends of a horizontal segment have the same color. The total number of horizontal crossings of the spatial seam on a loop has parity $w_x\bmod 2$, since each unoriented seam crossing is a directed crossing with sign $\pm1$. Each contributes the same $\chi(\alpha)$. Components with no exchanges have zero spatial winding.
>
> **⟨2⟩QED.** The termwise trace difference is zero if the total sign is one and is twice the original weight otherwise. In the latter case at least one component has odd spatial winding. The contour requires at least $M$ horizontal steps because each exchange crosses one spatial link.

**⟨1⟩2.** For a specified feasible loop geometry and one fixed color, with $k$ marked exchanges and total vertical length $\ell$, its untwisted weight density in the $k$ marked event times, after summing all other events, is at most
$$
 \gamma^k e^{-c_*\ell} Z((1-z_*)t).                                 \tag{4}
$$

> **⟨2⟩1.** In each interval between the marked times, also splitting at the time cut, the evolution is bounded by a compressed evolution on color pins $P_j$ for the current loop sites $W_j$. At a marked exchange the inserted operator has norm at most $\gamma$.
>
> **Proof.** The loop fixes the color on each occupied vertical segment. Therefore throughout the interval every site in $W_j$ stays in that color. In the nonnegative history expansion this restriction resums as $e^{\Delta_j P_j L_{1,M} P_j}$ on $P_j K_0$, where $\Delta_j$ is the interval length. Exchanges changing a pin have zero compression. Any leftover history constraints may be dropped in an upper bound because all history entries are nonnegative. At a specified marked exchange the fixed-color map is $\gamma|\alpha\alpha\rangle\langle00|$ or its adjoint on that bond, including at the seam in the untwisted comparison. With the appropriate endpoint projections it still has norm at most $\gamma$.
>
> **⟨2⟩2.** The ground-subtracted pinned evolution on interval $j$ has Schatten $t/\Delta_j$ norm at most
> $$
> e^{-c_* |W_j|\Delta_j}\ Z((1-z_*)t)^{\Delta_j/t}.
> $$
>
> **Proof.** On $P_jK_0$ its Schatten power is $\operatorname{Tr}_{P_jK_0}e^{t(P_jL_{1,M}P_j-\Lambda_M P_j)}$. Split the exponent into proportions $z_*$ and $1-z_*$. Use (2) to bound the first and min–max to bound the trace of the second by the uncompressed trace on $K_0$. Extend operators by zero on the orthogonal complement. A zero-dimensional pin space contributes zero, and intervals of zero length may be omitted.
>
> **⟨2⟩QED.** Use trace Hölder with the displayed exponents and operator norms for the marked exchanges. Since a feasible loop has no overlapping vertical segments on the same site, $\ell=\sum_j |W_j|\Delta_j$. The reciprocal exponents sum to one. This proves (4) and preserves the common ground subtraction throughout.

**⟨1⟩3.** Summing (4) over the possible winding loops proves (3).

> **⟨2⟩1.** Root a loop at one marked horizontal segment and traverse it in one direction. For $k$ horizontal steps, the spatial walks are overcounted by $M2^k$, with the starting site and the $k$ left/right choices.
>
> **Proof.** These choices record each successive segment's sites in traversal order. Time coincidences have zero measure. A loop with odd spatial winding has $k\ge M$ by ⟨1⟩1. The root and traversal may overcount a feasible history, which increases the sum of nonnegative weights. There are at most $d$ colors once the loop is chosen.
>
> **⟨2⟩2.** For each spatial walk the integration of $e^{-c_*\ell}$ over the root time and subsequent event times, with both time directions allowed per vertical segment, is at most $2t(2/c_*)^{k-1}$.
>
> **Proof.** On feasible loops, $\ell$ is the sum of the oriented vertical arc lengths between consecutive horizontal steps. Enlarge the domain using that sum as the exponent, dropping the disjointness and chronological constraints of an actual loop. For any one time on the circle, the integral of the exponential of minus $c_*$ times the directed arc length to the next time is at most $1/c_*$ in either direction. Integrate the $k-1$ free successive times with both choices and bound the final connecting segment by two. Integrate the root time over length $t$.
>
> **⟨2⟩QED.** With the factor two of ⟨1⟩1 the bound is at most $8d\gamma Mt Z((1-z_*)t)\sum_{k\ge M}u_*^{k-1}$. The summation uses nonnegative histories: for fixed marked times one orders them chronologically, resums the remaining events as in ⟨1⟩2 and then integrates over their possible rooted walks. This can first be done at finite history order and then by monotone convergence. The resulting geometric majorant gives (3).

**⟨1⟩4.** For $z_*=1/4$ and $t=2^M$, the relative trace error tends to zero.

**Proof.** Scalar Hölder on the eigenvalue weights on $K_0$ gives
$$
 \frac{Z((1-z_*)t)}{Z(t)}\le (d+1)^{z_*M} Z(t)^{-z_*}\le(d+1)^{z_*M},
$$
since $\Lambda_M$ is the unit top and $\dim K_0\le(d+1)^M$. By §1, $d=2^{32}+1$. Hence
$$
 u_*(d+1)^{1/4}=\frac{512(d+1)^{1/4}}{13\sqrt d}
      \le \frac{1024}{13d^{1/4}}\le\frac4{13}.
$$
This also gives $u_*<1$. Substituting $t=2^M$ in (3) bounds the relative trace error by $CM(8/13)^M$.

**⟨1⟩5.** The lowest scaled energy in $p$ satisfies (1).

**Proof.** For large $M$, ⟨1⟩4 gives $Z_\chi(2^M)\ge Z(2^M)/2\ge1/2$. If $\lambda_{p,M}=\max\operatorname{spec} L_{p,M}$, the dimension bound yields $Z_\chi(t)\le(d+1)^M e^{-t(\Lambda_M-\lambda_{p,M})}$. Set $t=2^M$ and take logs. The nonnegative lower bound follows from §2 ⟨1⟩2. Multiply by $M$ as in PR87.

**⟨1⟩QED.** The selected site is forced in dimension for this category by §1, and ⟨1⟩5 gives the same gap failure at every tied minimum and on every unbounded permitted schedule. A nonunit puncture whose scaled bottom tends to zero violates the uniform joint lower bound in PR1 input 1.

**Scope.** The pin estimate uses the precise relative strength and diagonal term of PR87 (2). The winding estimate also uses the inverse square-root corner amplitude and a large occupied dimension. It leaves the original small-dimensional trials open, including $\mathrm{Vec}_{\mathbb Z_2}$ and Haagerup. PR0 concerns the existence of some interaction, whereas (1) addresses the specific finite rule and bond given above.
