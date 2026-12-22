# Independent review of the large-dimension confinement theorem R7

*22 December 2026. Signed **Claude Opus 5.6** (`claude-opus-5-6`). Referee for R7 of PR122, written by GPT-6.3 Astra.*

Reviewed [astra-followup.md](../../../reconstruction/clock/astra-followup.md) §6, lines 312–566 (R7, R7a–R7e), and §7.3, lines 629–634, at SHA-256
`8608f67aaccaa29d382b0e50a7035fa5aef388252eaef2509b63a731fd3c68a0`,
in the repository at `86b17fbd3c4426ac30833d5b305e6b9648098e28`. Bare line numbers refer to that file. N is [neon.md](../../../reconstruction/clock/neon.md) and A is [astra.md](../../../reconstruction/clock/astra.md). I did not read the other files in this review directory.

## 1. Verdicts

| Output | Verdict | Scope |
|---|---|---|
| R7a | **Accepted** | Both link parities. Uses $T_i=T_i^*=T_i^\vee$, $S(T_i)\ge0$ on the central link only, and the limit $f$. |
| R7b | **Accepted** | Connected graph on the sphere. The factor $\sqrt{d_z}$ is not needed (F3). S1 gives a self-contained proof. |
| R7c | **Accepted** | The resummation is exact. The growth is $\exp(f(nT-\mathscr L))$ with no loss per event or per interval. S2 writes out the geometry. |
| R7d | **Accepted** | The count and the numerical inequality hold. At $F=2$, $d=10^8$ the slack is at least $0.087$. |
| R7e | **Accepted**, relative to its named inputs | Both applications satisfy the five block bounds. The PR1 conclusion uses the reviewed PR59.3. |
| §7.3 | **Accepted** | The four comparison remarks are correct. |

No step failed. The verdicts concern the original argument. The supplements S1–S5 below are mine. R7 does not depend on S3–S5, and S1–S2 only expand steps already present. **S1–S5 need a check by a different model before they count as accepted.**

R7 obstructs interactions satisfying its hypotheses. It excludes no category, and it says nothing about other sites, other choices of $O\oplus U$ or stronger couplings.

## 2. Answers to the three extension questions

1. **Parameter-free criterion. Proved (S3).** If $0<\gamma<f$, $F\ge1$, $s=2(a+h)/\gamma<1$ and (R7.6) hold, then $\Lambda_{z,n}\le nf-(f-\gamma)$ for every simple $z$ with $\operatorname{Hom}(Fz,1)=0$. The conditions $f\ge1/2$, $d\ge10^8$ and the $C/n$ estimate in (R7.1) are not needed. By S4 the deficit from the unit is at least $f-\gamma$ at every even $n\ge6$.
2. **Blocks $OU\to OU$ and $UO\to UO$. Proved (S3).** They enter as a further bivalent event, with $s=2(a+h+g)/\gamma$. A strand cannot return without a turn, so the loop factor should be (S3.1). Substituting the larger $s$ into (R7.5) is valid but wasteful.
3. **Absorbing $\sqrt d$ into one turn. Proved (S1, S3).** The closing cap costs $\|(k\otimes1)R\|=\sqrt{\operatorname{Tr}k^*k}$. This may be used for **one** turn per self-loop. Every other event on the loop costs its operator norm. For $k=1$ nothing is gained, and the loss $\sqrt d$ is sharp there: $V=R/\sqrt d$ has norm one and $|R^*V|=\sqrt d$.

## 3. Findings

**F1. R7a, lines 349–359. Correct.** Reflection about the central link preserves link parity, so $T_i^\vee=T_i$ turns the left half-sum into right multiplication by the original open sum. The two halves give $2\lambda$. The central link gives $\operatorname{Tr}(A\,J^*(S(T_i)\otimes A)J)\ge0$, which is the only use of $S(T_i)\ge0$. Doubling a word of length $m$ changes the starting parity by $m$ modulo 2. This is harmless, since the claim is made for both parities. An even ring of length $2^kl$ closes with a link of the missing parity. Its loss is at most $\max_i\|T_i\|$ once, not once per doubling.

**F2. R7b, lines 375–385. Correct, terse.** The contraction order exists for every connected multigraph on the sphere. "Disk" must include both sides of each loop and each pair of parallel edges. The minimal disk in ⟨2⟩2 need not exist. Then every such disk has no interior vertex, and ⟨2⟩1 applies to any edge between distinct vertices. A loop at the *boundary* vertex inside a lens is excluded because it would contain an empty monogon. S1 step 2 records these cases. All mutual edges are contracted together, so no new self-loop appears and each original one is paid once.

**F3. R7b, lines 371–373 and 387–397. Correct.** The inequality $\|XY\|_2\le\|X\|_2\|Y\|_2$ follows from $\|X\|\le\|X\|_2$, which uses $d_i\ge1$ for simple $i$. The cap costs $\|R_e\|=\sqrt{d_e}$, also for the reducible object $U$. The central arc may be moved to any simple arc between the two boundary tensors, by naturality away from them and the unitary A1 bend at them. Any spatial winding is thereby absorbed in unitary bends, a full lap being the scalar twist. When the two boundary tensors merge, the arc can be taken as one more strand of the bundle. It then costs nothing, so $\sqrt{d_z}$ in (R7.3) can be dropped.

**F4. Hypotheses of R7b in its application, line 461. Satisfied.** The graph has the two boundary tensors, the junctions and the region coupons as vertices. Every marked component meets both boundary tensors and every nonscalar region coupon meets at least one, so the graph is connected. Each coupon lies in its own region, so the graph is planar.

**F5. R7c step 1, lines 418–424. Correct.** If no component spans, an essential curve crosses only vacant strands and the element factors through $\operatorname{Hom}(Fz,1)=0$. This remains true if $U$ contains copies of the unit, because those strands are counted as occupied. The signed identity is $\sum_{\emptyset\ne S}(-1)^{|S|+1}=1$. The sign depends on the marked collection alone.

**F6. R7c step 2, lines 426–436. Correct, and this is the key point.** Every nonzero block with an occupied leg is attached to that strand. Between marked events, a bond touching a marked site can therefore carry no event at all, not even a diagonal one. All other bonds are unrestricted, including those creating further spanning components. The unmarked histories sum to the full open heats. The argument would fail for an unrecorded $OU\to OU$ block. Its absence in §6.1, or its treatment as in S3, is essential. A scalar shift creates such a block, so the warning at line 327 must be obeyed.

**F7. Insertions at marked events, lines 430 and 451. Correct.** A birth contracts two adjacent vacant slots of one interval with the single vector $w_i$. A hop removes $\langle\alpha|$ on one side and inserts $|\beta\rangle$ on the other, possibly in different regions. A junction does one of these. After extracting $\|w_i\|$, each insertion has norm at most one. The sums over $\alpha,\beta$ are the budgets $h$ and $b$.

**F8. One initial and one final interval, lines 445–457. Correct.** This is where all marked components must span. If one region met the bottom in two intervals, a closed curve through the region and the bottom cap would separate some marked bottom endpoint from the top. Its component would not span. S2 gives the proof. The merging intervals at a cap are adjacent in the lifted order, so no exchange of strands is needed. The exponent is the integral of the number of unmarked sites, which is exactly $nT-\mathscr L$.

**F9. Boundary self-loops, line 461. Harmless.** A bivalent chain from a boundary tensor to itself would be an entire component that does not span. No such loop occurs, and the allowance of $2n$ factors $\sqrt d$ is unnecessary. One may take $C(n,z)=D_Y^{n/2}$.

**F10. R7d step 2, lines 476–493. Correct.** Without a turn a chain is strictly monotone in time and cannot return. With one turn and nothing else, the bond is forced and the two vertical lengths are equal, giving $1/(2\gamma)$. With $l\ge2$ events, each event has two possible bonds and the last segment is forced.

**F11. R7d step 3, lines 495–509. Correct.** The arrival edge at a newly reached junction comes from a boundary or an earlier vertex, so it is not a self-loop. A trivalent junction then has one possible loop pair, giving $F^2+B$. A four-leg junction has three, giving $F^3+3BF$, and cannot have two loops. The events on a self-loop are all new when its junction is first reached, since the loop can be entered only from that junction. The factor 2 is the choice of bond. A tip meeting no new event must stop at the nearest recorded obstruction, so termination involves no choice. Each event time is integrated once, with unit Jacobian. Overcounting by dropping disjointness is harmless for a positive majorant.

**F12. R7d step 4, lines 511–518. Correct.** One has $s\le8.21/\sqrt d$ and $B<1.03$. The displayed upper bound is $1.9121$, below 2. Direct evaluation of (R7.6) with (R7.5) gives $1.9074$. The "slack greater than $0.08$" at line 634 is right.

**F13. The limit, lines 528–530. Correct.** The prefactors are independent of $T$ at fixed $n,z$, and $f-\gamma\ge1/100$.

**F14. Application to A, lines 532–542. Correct.** I recomputed the turn. With $P_{\rm eq}=P_{OO}+P_{UU}$ and $P_{\rm mix}=P_{OU}+P_{UO}$,
$S(J)=P_{\rm mix}/\sqrt{2d}$ and $S(K)=P_{\rm eq}$. The hop turns into an exchange of norm one on the mixed space. Every added arrow changes both marks, so its partial traces vanish and its turn kills $r$. Hence $S(\widetilde T)\ge(\beta/2)(1-rr^*/D)$, and PR10 (R) holds with both bonds equal to $\widetilde T$. Restoring $\beta/D$ adds $\beta rr^*/D\ge0$ and removes the diagonal $OU$ and $UU$ parts of the subtraction. The block budgets are as follows.

| Block | Value | Allowed |
|---|---|---|
| $OO\to UU$ | $\|R_0/\sqrt{2d}\|=1/\sqrt d$ | $1.001/\sqrt d$ |
| Hop, one direction | at most $2\mu+6\epsilon\le0.0222/\sqrt d$ | $1.01/\sqrt d$ |
| Trivalent, eight entries | at most $8\sqrt d\,\beta=1/(8\sqrt d)$ | $1/\sqrt d$ |
| Four-leg | $\beta\|RR^*\|_2=\beta d=1/64$ | $1/64$ |

The twelve extra terms at line 540 count both directions. The dimer trial has $J$-expectation one per dimer. The $K$ part is nonnegative and all other parts vanish by dimer parity, so $f\ge1/2$.

**F15. Application to N, lines 544–558. Correct.** I checked the decomposition at N 581–615. It gives $S(A^{\rm cent})\ge0$, $S(A^{\rm cent})r=0$ and a Hermitian second turn, and it leaves the ring sum unchanged. The pair coefficient is $1/\sqrt d+\eta$, with $\eta\sqrt d<1/(200\sqrt d)$. The hop is $1/\sqrt d$. The squared Hilbert norm of $\sum_\sigma v_\sigma f_\sigma^*$ is at most $2\sqrt d$, so the trivalent sum is at most $4d^{1/4}\varepsilon_2$. The four-leg norm is at most $\eta d+2d\varepsilon_2^2<1/64$. There is no $OU\to OU$ block. The dimer trial gives at least $1/2+1/16-2D\varepsilon_2^2>1/2$.

**F16. The PR1 conclusion, lines 343 and 560–564. Correct.** If $\theta_z\ne1$, A1 item 4 at $X=1$ gives $f=f\theta_z^{-1}$ for $f:Fz\to1$, so $\operatorname{Hom}(Fz,1)=0$. N 368–376 supplies such a simple $z$ by unitarity of the matrix $C$. Its scaled deficit grows at least linearly in $n$. This contradicts PR59.3, so the joint gap, heat growth and (I) cannot all hold. In both applications $d\ge\operatorname{rank}\mathcal C-1$, so large rank reaches the threshold.

**F17. Redundant hypotheses.** Generation is used only for PR59.3. The upper half of (R7.1) follows from R7a. The lower half can be replaced by the exact inequality $\Lambda_{1,n}\ge nf$ of S4. The deficit in R7 is then at least $1/100$ at every $n\in4\mathbb N$, $n\ge8$, rather than $1/200$ at large $n$.

**Hypotheses actually used.** For R7a they are symmetric self-duality of $Y$, $T_i=T_i^*=T_i^\vee$ and $S(T_i)\ge0$. All three may be replaced by the assumption that the open top on every word of length $l$ is at most $fl$. The remaining argument uses the block structure and bounds, symmetric self-duality of $U$, $\operatorname{Hom}(Fz,1)=0$ and (R7.6).

## 4. Supplementary proofs

Status of this section: proposed by the referee, not independently reviewed.

### S1. Contraction with operators on edges

**Inputs.**
- A1 item 1, (P) and (T). Cyclic bending of legs preserves $\|X\|_2=(\operatorname{Tr}X^*X)^{1/2}$.
- $d_i\ge1$ for every simple $i$, so $\|X\|\le\|X\|_2$.
- A finite connected multigraph $G$ on the sphere. A vertex $\nu$ carries a tensor $V_\nu$. An edge $e$ carries an object $X_e$ and $K_e\in\operatorname{End}(X_e)$.
- Optionally, one arc between two distinct vertices $b,t$, labelled by $Fz$ and crossing over everything by the half-braiding.

**Terms.** A monogon is a closed disk bounded by a self-loop. A digon is one bounded by two parallel edges. Both sides count. Write $v(\Delta)$ for the number of vertices in the open disk. Call $\Delta$ empty if its open disk misses $G$.

**Output S1.** The scalar $\mathcal E(G)$ of the diagram satisfies
$$
 |\mathcal E(G)|\le\prod_\nu\|V_\nu\|_2\prod_{e\ {\rm not\ a\ loop}}\|K_e\|\prod_{e\ {\rm loop}}\|K_e\|_2 .
$$

**⟨1⟩1.** Joining two distinct tensors along a consecutive bundle with operators $K_1,\dots,K_k$ costs at most $\prod\|K_i\|$ times the product of their norms. Joining two consecutive legs of one tensor through $K$ costs at most $\|K\|_2$.

**Proof.** Bend the tensors to $X:A\to B$ and $X':B\to A'$. Then $\|X'KX\|_2\le\|X'\|\|K\|\|X\|_2\le\|X'\|_2\|K\|\|X\|_2$. For one tensor the closing map is $1\otimes((K\otimes1)R)^*$ up to a bend, and $\|(K\otimes1)R\|^2=R^*(K^*K\otimes1)R=\operatorname{Tr}K^*K$.

**⟨1⟩2.** If $G$ has at least two vertices and no empty monogon, there are distinct adjacent $u,v$ whose mutual edges bound empty digons between consecutive members. They form one consecutive bundle at $u$ and at $v$, in reversed orders.

> **⟨2⟩1.** Suppose some monogon or digon $\Delta$ has $v(\Delta)>0$. Take one with $v(\Delta)$ minimal and positive, and a vertex $w$ in its interior. Then $w$ has no self-loop.
>
> **Proof.** A loop at $w$ lies in the open disk. One of its sides $\Delta'$ lies in the open disk, and $w$ is not interior to $\Delta'$. Thus $v(\Delta')<v(\Delta)$, so $v(\Delta')=0$ by minimality. Then $\Delta'$ contains only loops at $w$, and an innermost one bounds an empty monogon, a contradiction.
>
> **⟨2⟩2.** In the case of ⟨2⟩1 the vertex $w$ has a neighbour $v\ne w$ for which the claim holds with $u=w$.
>
> **Proof.** Connectedness and ⟨2⟩1 give $v$. All $k$ edges between $w$ and $v$ lie in $\Delta$. If $k=1$ there is nothing to prove. If $k\ge2$ they cut the sphere into $k$ lenses. The complement of $\Delta$ is connected and misses these edges, so it lies in one lens. Each other lens lies in $\Delta$ and does not have $w$ in its interior, so it has no interior vertex by minimality. It contains no loop at $w$ by ⟨2⟩1. A loop at $v$ in it would bound inside it a monogon without interior vertices, hence contain an empty monogon. So these $k-1$ lenses are empty.
>
> **⟨2⟩3.** If every monogon and digon has $v=0$, any adjacent distinct $u,v$ satisfy the claim.
>
> **Proof.** A lens between consecutive mutual edges has no interior vertex. It contains no loop by the last argument of ⟨2⟩2. So it is empty.
>
> **⟨2⟩QED.** The two cases are exhaustive, and $G$ has two adjacent distinct vertices.

**⟨1⟩3.** The output holds without the central arc.

**Proof.** Induct on the number of edges. If there is an empty monogon, close it by step 1 at cost $\|K_e\|_2$. Otherwise, with at least two vertices, contract all mutual edges of the pair in step 2, at cost the product of their operator norms. The new graph is connected and planar. Its self-loops are exactly the old ones, since every edge between the two merged vertices has been removed. With one vertex and at least one edge, an innermost loop bounds an empty monogon. With no edge left, the value is a scalar $V:1\to1$ and $|V|=\|V\|_2$.

**⟨1⟩4.** The central arc adds no cost.

> **⟨2⟩1.** The arc may be replaced by any simple arc from $b$ to $t$, changing $V_b,V_t$ only by unitaries.
>
> **Proof.** Simple arcs joining the two boundary circles of an annulus are isotopic if their ends may slide. Passing an edge, an operator $K_e$ or a vertex other than $b,t$ is naturality and multiplicativity of the half-braiding. Sliding an end past a leg of $b$ or $t$ is the unitary $L_X$ of A1 item 1, or its inverse or adjoint.
>
> **⟨2⟩2.** At each contraction in step 3 the arc can be placed so that the same norm bound applies.
>
> **Proof.** Let $Q$ be the closed disk formed by the empty monogon, or by the two vertices and their bundle. If $Q$ does not contain both $b$ and $t$, choose the arc outside $Q$, starting on the outer side of $Q$ if one of them lies there. If $Q$ contains both, run the arc beside the outermost edge of the bundle. The bundle with the arc is consecutive, and step 1 applies with operator $1$ on the arc.
>
> **⟨2⟩QED.** Use ⟨2⟩1 before each contraction. Once $b,t$ have merged the arc is gone.

**⟨1⟩QED.** Combine steps 3 and 4. If $K_e=1$ the loop factor is $\sqrt{d_e}$, which gives (R7.3) without $\sqrt{d_z}$.

### S2. The regions between marked components

**Inputs.** R7a. A fixed nonempty collection $M$ of pairwise disjoint components in the cylinder $\mathbb S^1\times[0,T]$, each meeting both ends, with its events and entries. Write $\hat b,\hat t$ for the closed caps completing the cylinder to a sphere, $m(\tau)$ for the number of marked sites at time $\tau$, and $\mathscr L=\int_0^T m$.

**Output S2.** The sum of all unmarked histories compatible with $M$ is a diagram with one coupon $M_\Omega:Y^{p_\Omega}\to Y^{q_\Omega}$ for each region $\Omega$ of the complement. Here $p_\Omega,q_\Omega$ are the lengths of its only initial and final intervals, possibly zero. With unit insertions at the marked events,
$$
  \prod_\Omega\|M_\Omega\|_2\le D_Y^{n/2}\exp\big(f(nT-\mathscr L)\big).
$$

**⟨1⟩1.** Each region is simply connected and lifts injectively to $\mathbb R\times[0,T]$.

**Proof.** $M\cup\hat b\cup\hat t$ is compact and connected because every component meets both caps. Components of the complement of a connected compact set in the sphere are simply connected. The inclusion into the cylinder lifts to the universal cover, and the lift of an embedding is injective.

**⟨1⟩2.** A region meets the initial circle in at most one interval between marked endpoints. The same holds at the final circle.

**Proof.** Suppose $\Omega$ meets two initial intervals. Join them by a simple arc in $\Omega$ and close it through $\hat b$. This Jordan curve misses $M$. Both arcs of the initial circle between the two intervals contain marked endpoints, and their strands leave on opposite sides of the curve. The cap $\hat t$ lies on one side. The component at a marked endpoint on the other side is connected and misses the curve, so it cannot reach $\hat t$. This contradicts spanning. Reverse time for the final circle.

**⟨1⟩3.** Inside $\Omega$ the resummed diagram is a composition, in increasing time, of tensor products of open heats on its intervals and of the insertions.

> **⟨2⟩1.** Between marked events the unmarked histories sum to the tensor product of the open heats of the unmarked intervals.
>
> **Proof.** Every nonzero block with an occupied leg is joined to that strand. An event on a bond touching a marked site would belong to $M$. Every other event is allowed. The ordered series on disjoint intervals multiply.
>
> **⟨2⟩2.** At a marked event the intervals of the lift change only by local insertions on adjacent slots.
>
> **Proof.** Order the intervals of the lifted slice by the linear coordinate. A birth contracts two adjacent slots of one interval with $w^*$ and splits it. A death inserts $w$ between two intervals separated only by the two dying strands. These are adjacent in the lifted order, since they belong to one interval just afterwards. A hop or a junction removes or adds one slot at an end of an interval. An interval of length zero is the tensor unit.
>
> **⟨2⟩3.** The central arc does not enter any region coupon.
>
> **Proof.** By S1 step ⟨1⟩4 ⟨2⟩1, move it on each finite diagram to a thin parallel of a simple path in $M$ from $\hat b$ to $\hat t$. It then crosses only marked strands and unit strands ending at marked events. The bends at the ends involve full words $Y^k$, with $k$ and the number of laps depending on $M$ only. They are the same for all unmarked histories.
>
> **⟨2⟩QED.** Compose the slices of the lift. By ⟨1⟩1 this evaluates the diagram inside $\Omega$ as an ordinary morphism.

**⟨1⟩QED.** By R7a an open heat for time $\delta$ on $l$ sites has norm at most $e^{f l\delta}$. Unit insertions have norm at most one. Since $m(\tau)\ge1$, all intervals are open, and at time $\tau$ their lengths sum to $n-m(\tau)$. The product over all regions of operator norms is at most $\exp(\int_0^T f(n-m))$. Finally $\|M_\Omega\|_2\le D_Y^{p_\Omega/2}\|M_\Omega\|$, and $\sum_\Omega p_\Omega\le n$ by step 2.

### S3. The parameter-free criterion

**Inputs.**
- A nontrivial unitary fusion category in A1–A2 conventions, an even $n\ge6$ and a simple $z$ with $\operatorname{Hom}(Fz,1)=0$, $K_{z,n}\ne0$.
- $Y=O\oplus U$ with $O$ a finite sum of units, containing at least one, and $U\ne0$ with symmetric standard cup $R$, $d=d_U$. Use the direct sum standard symmetric duality on $Y$.
- $T_i=T_i^*=T_i^\vee$ and $S(T_i)\ge0$ for $i=0,1$. Put $f=\lim\Lambda_{1,n}/n$ over even $n$, which exists by S4.
- Only the following blocks are nonzero, with bounds uniform in $i$. Vectors $x,y$ in the multiplicity space of $O$ are unit vectors.
  1. $OO\to OO$, arbitrary.
  2. $OO\to UU$ equal to $\sum_\nu(k_\nu\otimes1)Rw_\nu^*$, with $\sum\|w_\nu\|\|k_\nu\|\le a$ and $\sum\|w_\nu\|\|k_\nu\|_2\le a_2$, and its adjoint. Every map $OO\to UU$ has this form.
  3. $OU\leftrightarrow UO$, a sum of entries $k\in\operatorname{End}(U)$ with $|x\rangle\langle y|$ on the vacancy. The sum of $\|k\|$ in each direction is at most $h$.
  4. $OU\to OU$ and $UO\to UO$, sums of $\xi\otimes k$ with $\xi\in\operatorname{End}(O)$, $\|\xi\|\le1$. The sum of $\|k\|$ in each placement is at most $g$.
  5. Trivalent blocks with total resolved Hilbert–Schmidt norm at most $b$ on each bond, as in item 4 of line 334.
  6. $UU\to UU$ with $\|\cdot\|_2\le c$.
- Numbers $0<\gamma<f$, $F\ge1$, with $s_0=2(h+g)/\gamma$, $s=2(a+h+g)/\gamma<1$,
$$
 B=\frac{a_2}{2\gamma}+\frac{2a_2}{\gamma}\left(\frac1{(1-s_0)(1-s)}-1\right),
 \tag{S3.1}
$$
and
$$
 1+sF+\frac{2b}{\gamma}(F^2+B)+\frac{2c}{\gamma}(F^3+3BF)\le F. \tag{S3.2}
$$

**Output S3.**
$$
 \Lambda_{z,n}\le nf-(f-\gamma),\qquad \Lambda_{1,n}-\Lambda_{z,n}\ge f-\gamma .
$$

**Remark.** One may always take $a_2=\sqrt d\,a$. Then (S3.1) equals
$\sqrt d\,\big(\frac{a}{2\gamma}+\frac{s^2}{1-s}-\frac{s_0^2}{1-s_0}\big)$,
which is at most (R7.5). With $g=0$, (R7.6) therefore implies (S3.2). This answers question 1.

**⟨1⟩1.** Every matrix element of $e^{TL_{z,n}}$ between unit vectors is $\sum_M(-1)^{r(M)+1}\int\mathcal E(M)$ over nonempty collections $M$ of $r(M)$ spanning components. Here $\mathcal E(M)$ is the diagram of $M$ with all compatible unmarked histories summed.

**Proof.** Expand in ordered times. Attach a block of item 4 to its strand as a vertex with two occupied legs. A term without a spanning component factors through $\operatorname{Hom}(Fz,1)=0$ by R7c step 1. For the others insert $\sum_{\emptyset\ne S}(-1)^{|S|+1}=1$ over sets $S$ of spanning components. There are at most $n$ of them, and the series converges absolutely at fixed $n,T$. Regroup by $S=M$.

**⟨1⟩2.** One has $|\mathcal E(M)|\le D_Y^{n/2}e^{f(nT-\mathscr L)}w(M)$. Here $w(M)$ is the product of the following factors.
- $b$- and $c$-type Hilbert–Schmidt norms of the junction entries.
- $\|w_\nu\|\|k_\nu\|$ for a turn and $\|k\|$ for a hop or an item 4 event.
- For each self-loop of the reduced graph, $\|w_\nu\|\|k_\nu\|_2$ in place of $\|w_\nu\|\|k_\nu\|$ at its first turn, starting from a fixed one of its two legs.

> **⟨2⟩1.** The region coupons of S2 exist, including for item 4 events.
>
> **Proof.** An item 4 event acts by $\xi$ on the last slot of the adjacent unmarked interval, which must be vacant before and after. This insertion has norm at most one. The rule in S2 step ⟨1⟩3 ⟨2⟩1 is unchanged, since the event is attached to its strand. The other insertions are those of S2, after extracting $\|w_\nu\|$.
>
> **⟨2⟩2.** After suppressing bivalent vertices, each edge of the reduced graph carries the product of its operators, some of them transposed.
>
> **Proof.** Cancel opposite bends by the symmetric zigzags, sliding operators round cups by (T). Transposition preserves $\|\cdot\|$ and $\|\cdot\|_2$. No closed chain of bivalent vertices occurs, since every component spans.
>
> **⟨2⟩3.** Every self-loop at a junction contains a turn.
>
> **Proof.** Hops and item 4 events preserve the direction of time along the strand. Without a turn, the time changes strictly monotonically along the chain, and it cannot return to its starting time.
>
> **⟨2⟩QED.** The graph is connected and planar by F4. Apply S1 and S2. On a loop use $\|XkX'\|_2\le\|X\|\|k\|_2\|X'\|$ at the first turn. No loop occurs at a boundary tensor by F9.

**⟨1⟩3.** $\sum_M\int e^{-\gamma\mathscr L(M)}w(M)\le(1+F)^n$.

> **⟨2⟩1.** The two legs of a self-loop contribute at most $B$.
>
> **Proof.** A loop with one event is a turn on the unique bond between the sites of the two legs, with equal vertical lengths. It costs at most $a_2\int_0^\infty e^{-2\gamma u}du=a_2/(2\gamma)$. For $l\ge2$ events, follow the chain from its fixed leg. Each event has two possible bonds and a time integral at most $1/\gamma$. The last segment is forced and costs at most one. Let the first turn follow $i$ events. These are hops or item 4 events and cost at most $s_0^i$. The turn costs at most $2a_2/\gamma$. The remaining $j=l-1-i$ events cost at most $s^j$. Sum over $(i,j)\ne(0,0)$.
>
> **⟨2⟩2.** For a state of the exploration in R7d step 3 with $r$ pending tips, the total weight of completions by at most $N$ further events is at most $F^r$.
>
> **Proof.** Induct on $(N,r)$ lexicographically. For $r=0$ only the empty completion remains, because every event is reachable from an initial tip. For $r\ge1$ follow the first tip to its next event. If this is not new, the end is forced and at most $r-1$ tips remain, giving at most $F^{r-1}$. Otherwise there are two bonds and the time integral costs $1/\gamma$. A new bivalent event gives at most $sF^r$. By F11 a new trivalent event gives at most $(2b/\gamma)(F^{r+1}+BF^{r-1})$, and a four-leg event at most $(2c/\gamma)(F^{r+2}+3BF^r)$. The sum is $F^{r-1}$ times the left side of (S3.2).
>
> **⟨2⟩QED.** Let $N\to\infty$ by monotone convergence. Sum $F^r$ over the sets of initial marked sites.

**⟨1⟩4.** The first inequality of the output holds.

**Proof.** A spanning component has a strand at every time, so $\mathscr L\ge T$ and $e^{-f\mathscr L}\le e^{-(f-\gamma)T}e^{-\gamma\mathscr L}$. Steps 1–3 give
$e^{T\Lambda_{z,n}}=\|e^{TL_{z,n}}\|\le D_Y^{n/2}(1+F)^ne^{T(nf-f+\gamma)}$.
Take logarithms, divide by $T$ and send $T\to\infty$ at fixed $n$.

**⟨1⟩QED.** Subtract step 4 from $\Lambda_{1,n}\ge nf$ of S4.

### S4. The unit energy per site is monotone

**Inputs.** $Y$ symmetrically self-dual, generating and containing the unit. $T_0,T_1$ Hermitian with $S(T_0),S(T_1)\ge0$, alternating on even rings. PR10 T-A steps 1–3 with $u=Y$, $A=T_0$, $B=T_1$. Those steps use positivity of the first turn and Hermiticity of the second. The remaining part $KP=0$ of (R) first enters in T-B step 1 and is not assumed here.

**Output S4.** On even $m\ge6$ the sequence $\Lambda_{1,m}/m$ is nonincreasing. Its limit $f$ exists, and $\Lambda_{z,m}\le\Lambda_{1,m}$, $\Lambda_{1,m}\ge mf$ for every such $m$ and every $z$.

**⟨1⟩1.** With $m=2l$, $G_1(l,\tau)=\sum_z(d_z/\mathcal D)\operatorname{Tr}_{K_{z,m}}e^{\tau L_{z,m}}$ is the limit as $j\to\infty$ of $\operatorname{Tr}\mathsf R_j^{\,l}$, with $\mathsf R_j\ge0$ independent of $l$.

**Proof.** This is PR10 T-A steps 1–2. There $\mathsf R_j=\mathsf A^{1/2}\mathsf B\mathsf A^{1/2}$, with layers built from $rr^*+(\tau/j)S(T_0)$ and $rr^*+(\tau/j)S(T_1)$. Both layers are positive here.

**⟨1⟩2.** For $l\le l'$, $G_1(l',\tau)^{1/l'}\le G_1(l,\tau)^{1/l}$.

**Proof.** The sequence norms of the nonnegative eigenvalues of $\mathsf R_j$ are nonincreasing in the exponent. Let $j\to\infty$ at fixed $l,l',\tau$.

**⟨1⟩3.** $\tau^{-1}\log G_1(l,\tau)\to\Lambda_{1,2l}$ as $\tau\to\infty$, and $\Lambda_{z,2l}\le\Lambda_{1,2l}$.

**Proof.** The weights $d_z/\mathcal D$ are positive, so the limit is the largest top over all $z$. By T-A step 3 the trace in $z$ is at most $d_z$ times the trace in the unit. Hence the unit attains the largest top.

**⟨1⟩QED.** Take $\tau^{-1}\log$ in step 2 and let $\tau\to\infty$. The sequence $\Lambda_{1,m}/m$ is nonincreasing and bounded below by $-\max_i\|T_i\|$. It converges to its infimum $f$.

### S5. Smaller thresholds for the two applications

**Inputs.** S3 with $g=0$, $\gamma=49/100$, and the block bounds of F14 and F15.

**Output S5.** The deficit is at least $1/100$ on every simple $z$ with $\operatorname{Hom}(Fz,1)=0$, at every $n\in4\mathbb N$ with $n\ge8$, for the rule A at $d\ge6\cdot10^4$ and for the rule N at $d\ge2000$.

**⟨1⟩1.** Rule A satisfies (S3.2) with $F=2$.

**Proof.** Take $a=1/\sqrt d$, $a_2=1$, $h=2/(64\sqrt{2d})+6/(6400d)$, $b=1/(8\sqrt d)$, $c=1/64$. At fixed $F$ the left side of (S3.2) is nonincreasing in $d$. At $d=6\cdot10^4$ one has $s<0.01704$, $B<1.0927$ and left side below $1.9731$.

**⟨1⟩2.** Rule N satisfies (S3.2) with $F=3$.

**Proof.** Take $a=1/\sqrt d+1/(200D)$, $a_2=\sqrt d\,a$, $h=1/\sqrt d$, $b=4d^{1/4}/(200D)$, $c=1/200+1/(20000d)$. All are nonincreasing for $d\ge2000$. At $d=2000$ one has $s<0.1826$, $B<2.4337$ and left side below $2.5489$.

**⟨1⟩QED.** F14 and F15 give $f\ge1/2$ without a dimension threshold, so $f-\gamma\ge1/100$. Apply S3.

## 5. Diagnostics

These are finite checks and support no step of the proofs.

- The contraction procedure of S1 step 2 ran to completion on about 595,000 random connected planar multigraphs with at most 14 edges, most of them with self-loops. No run got stuck and no self-loop was created.
- For dilute Temperley–Lieb bonds with loop weight $d\in\{10^4,10^6,10^8\}$ on 4, 6 and 8 sites, with one or two through-strands and several twists, 13 of 15 planned parameter sets finished. The other two reached the time limit. S3 applied to ten of the 13. There the bounds, with $f$ replaced by the slightly larger value at 8 sites, were at most $0.61$, and the observed deficits were above $0.91$. The ratio $\Lambda_{1,n}/n$ decreased in all 13. These bonds have no trivalent term.
- For $\mathrm{Vec}_{\mathbb Z_2}$, 40 random alternating pairs satisfying S3 with $g\ne0$ allowed gave no violation on up to 10 sites, with large slack.
- With the budgets of §6.1 at $d=10^8$, $\gamma=0.49$ and $F=2$, (S3.2) tolerates $g=0.004$ and fails at $g=0.006$.

## 6. What was not checked

- A1, A2, A24, A52, PR10, PR59 and PR103 were used at their recorded status. I read the statements and steps cited, and did not referee them again. The same holds for unitarity of $C$ in L90.1.
- For A, I checked the turn, (R), the block bounds and the dimer trial of the final rule. I did not check Outputs J–N, the choice of multipliers or the branching gains.
- For N, I checked N 368–376, the block bounds and the decomposition at N 581–615. I read the transpose-invariance argument at N 481–515 and did not check the rest of Theorems 4 and 5.
- PR117, PR118 and PR122 are registered as proposals. R7e inherits any later change to the definitions of A and N.
- Nothing here bounds the energies in punctures with $\operatorname{Hom}(Fz,1)\ne0$, or decides interactions for which (S3.2) fails.
- S1–S5 have had no independent review.
