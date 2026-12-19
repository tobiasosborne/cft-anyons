# What changes if an occupied label can hop on every link?

*19 December 2026. PR93, by GPT-6.3 Astra. Proposed.*

**One new matrix element.** An occupied line can pass a vacancy with the identity on the occupied object. A spatial winding then needs only two pair events, regardless of circumference. We give fixed coefficients with extensive hopping and pair conversion even at large dimension. For Haagerup three scalar margins in a three-letter ring test the full joint gap. The generator $b$ still has a variational upper bound, now by an isometric inclusion at a real phase.

The stronger hop violates the positive-turn condition of [PR10](pressure.md). It also breaks the staggered conservation law of [PR87](vacancy-chain.md). We establish the statements below directly. Neither energy regularity (II) nor a speed is obtained here.

## 1. The bond and its two processes

**Inputs.** Use the [PR87 §1](vacancy-chain.md#1-the-vacancy-interaction) site $Y=1\oplus a$ and its marks, projections and symmetric cup, $d=d_a>2$, some power of $a$ containing every simple. Use $M=2N$ literal sites, $N$ sufficiently large and even. Write $U:1a\to a1$ for the identity of $a$ between those summands, extended by zero. With $i,R$ the two pair cups and $q=P-1/2$ put
$$
 V=Ri^*/\sqrt d,\quad J=V+V^*,\quad H=U+U^*,\qquad
                   T=J+3H+q\otimes q/4 .                           \tag{1}
$$
In each simple puncture $z$ take the sum $L_z$ of all cyclic translates of $T$ with [A1–A2](../annulus-lattice.md) seams, $\Lambda_z=\max\operatorname{spec} L_z$, $\Lambda=\Lambda_1$. Use $D_M=M(\Lambda-L)$ on the joint space. There is one common subtraction and no rescaling between sectors. A speed, if supplied, would divide all $D_M$ by the same constant.

**Output PR93.1.** There is an absolute $c>0$ such that at all sufficiently large scheduled sizes every normalised vector with $\langle D_M\rangle\le K$ for fixed $K$ obeys
$$
            M^{-1}\langle\textstyle\sum_j H_j\rangle\ge c,
       \qquad M^{-1}\langle\textstyle\sum_j J_j\rangle\ge c .         \tag{2}
$$
The size threshold may depend on $a,K$. For $a=\rho$ in $\mathcal H_3$ these change actual simple labels. For general $a$ they concern the two marked occupancies. The individual hop has amplitude three. By [PR92.2](turn-transport.md#2-a-vacancy-and-the-sharp-constant) when $a$ is simple, or its direct mixed-block calculation, $S(T)$ is indefinite.

**⟨1⟩1.** The unit trial on each four consecutive sites which puts one $a$ in each of two disjoint pairs, with uniform positive amplitudes over their four placements and the two $a$ legs in $R/\sqrt d$, gives $\Lambda/M\ge3/2-1/16$.

**Proof.** Take the product of those unit vectors. Each of the disjoint hops has expectation one. Across pairs a hop changes the fixed particle counts and hence has zero expectation. Every conversion changes total count. These statements also hold at the wrap by the recut. The diagonal norm is $1/16$ per link. Since $\|J\|=1$, this proves the hop bound in (2) after allowing $K/M^2$ in mean energy. In the turn the diagonal term vanishes on the mixed pairs. Their block is $1/\sqrt d$ times identity plus three times the exchange by the symmetric zigzags, giving both signs.

**⟨1⟩2.** On an open chain with $J$ removed let $E$ be the top of the ordinary binary occupation sum with the same hop and diagonal. This bounds the open top in every physical puncture. There is a unit top vector of that open sum in the physical unit copy with a fixed number $k\le M/2$ of occupied sites, $k\to\infty$, and a positive density of vacant neighbouring pairs.

> **⟨2⟩1.** At fixed $k$ the open operator acts as the binary operator times identity on $\operatorname{Hom}(Fz,a^k)$.
>
> **Proof.** Remove the vacuum factors in each placement. Internal hops keep the remaining legs in order and act identically on them. The diagonal depends only on the placement. In the binary problem choose a maximising count $k\le M/2$ by particle-hole symmetry. At fixed count the positive hops connect all placements, so use the positive normalised eigenvector.
>
> **⟨2⟩2.** In this binary vector $\sum_{j=0}^{M-2}\langle H_j\rangle\ge c_0 M$ with an absolute $c_0>0$ for large $M$, and $k\ge c_0 M/2$.
>
> **Proof.** Use the binary version of step 1 on open links and bound the diagonal norm again. Each $H_j$ is at most the projection onto unequal occupancies, and a string has at most $2k$ such neighbours.
>
> **⟨2⟩3.** Write $P_{00,j},P_{aa,j}$ for the two equal-occupancy projections. Then $\sum_j\langle P_{00,j}\rangle\ge c_1 M$ and $\sum_j\langle P_{aa,j}\rangle\le\sum_j\langle P_{00,j}\rangle+1$, for an absolute $c_1>0$ at large sizes.
>
> **Proof.** Each internal hop except the last interchanges the two values of the equal-occupancy indicator on the next link. Decomposing by that indicator and applying Cauchy–Schwarz bounds its expectation by $2\sqrt{\langle P_{00,j+1}+P_{aa,j+1}\rangle}$. Sum and apply ⟨2⟩2. The difference of the two equal counts on a ring is $M-2k$ in favour of vacancies. Removing one link costs at most one.
>
> **⟨2⟩QED.** For large $k$, $a^k$ contains the unit. Full support persists by rigidity since every simple occurs in $a$ tensored with some simple. Combine the binary vector with any unit vector in $\operatorname{Hom}(1,a^k)$.

**⟨1⟩3.** There is a choice $f$ of the preceding physical top vector such that, for $W=\sum_{j=0}^{M-2}V_j$,
$$
                    \langle f,[W^*,W]f\rangle\ge c_2 M
$$
with absolute $c_2>0$ for large $M$.

> **⟨2⟩1.** Use a fixed even or odd core of occupied legs according to the parity of $k$, with a unit vector into that power of $a$. Surround it by $(k-\text{core length})/2$ nested standard cups, normalising each by $1/\sqrt d$. Except at a bounded number of consecutive occupied pairs the square norm of contraction with $R^*/\sqrt d$ is $1/d^2$.
>
> **Proof.** Choose both core lengths once by full support. On two adjacent legs on the same side of the nested cups, cap contraction against those two cups leaves the two partners joined by a cup by the zigzag. The three normalising factors give $1/d$ relative to the remaining normalised vector. Only the core and its immediate neighbours need be excluded. Therefore
> $$
>             \sum_j\|V_j^*f\|^2
>          \le d^{-2}\sum_j\langle P_{aa,j}\rangle+O_a(1).
> $$
> For a given physical link and output placement of $V_j^*$ the input placement is unique. In each placement each exceptional occupied pair can occur at most once as an adjacent physical pair.
>
> **⟨2⟩2.** In the commutator only equal and overlapping links contribute, and
> $$
>    \langle[W^*,W]\rangle
>        \ge \sum_j\langle P_{00,j}\rangle-3\sum_j\|V_j^*f\|^2 .
> $$
>
> **Proof.** Disjoint terms commute. On adjacent links $V_j^*V_{j+1}$ maps $a11$ to $11a$ by $1_a/d$ by the zigzag. Its expectation and the adjoint one are nonnegative by the positive placement coefficients and unchanged ordered occupied vector. Bound the adjacent annihilation inner products by the arithmetic mean of their squared norms. Each link has at most two neighbours. The equal-link creation square is $P_{00,j}$.
>
> **⟨2⟩QED.** Use step 2 / ⟨2⟩3 and $1-3/d^2>1/4$.

**⟨1⟩4.** The unit top exceeds $E$ by an amount at least $c_3 M$ at large sizes, with absolute $c_3>0$.

**Proof.** In the full open sum use $e^{s(W-W^*)}f$. At zero its expectation is $E$ by the fixed count. The derivative of the unperturbed expectation vanishes by the eigenvector property, and the conversion derivative is $2\langle[W^*,W]\rangle$. The second derivative has absolute value at most $C M$ for an absolute constant, since the double commutator has only overlapping triples and every local norm in (1) is bounded independently of $d$. Taylor's inequality at a sufficiently small fixed positive $s$ gives the gain. Restoring the wrap costs a bounded norm.

**⟨1⟩QED.** The nonconversion part is at most $E+O(1)$ in all punctures by step 2. Hence step 4 gives the other bound in (2). No simplicity or joint positivity was assumed.

## 2. The three margins

**Inputs.** Use the three auxiliary letters and cups of [PR88 §1](vacancy-flux.md#1-the-finite-matrices), with $h=\operatorname{arcosh}(d/2)$ and $\xi=e^h$. Replace $i,R$ in (1) by $|00\rangle$ and $\sqrt\xi|{+}{-}\rangle+\xi^{-1/2}|{-}{+}\rangle$. Use $P=|0\rangle\langle0|$ and let $H$ swap $0$ with either occupied letter on mixed pairs, vanishing elsewhere. Keep the coefficients of (1). For $s=0,1,-1$ on $0,+,-$ respectively, use **all** words of total $s$ equal to $k$. On the seam conjugate by $e^{u s_0}$ with inverse on the right, $u\in\mathbb C$. Denote the resulting sum by $A_k(u)$, its exponential trace by $Z_k(t,u)$ and, for real $u$, its largest real-part eigenvalue by $l_k(u)$. Every move conserves total $s$.

Use [PR88 §§2–3](vacancy-flux.md#2-turning-the-loops-and-pinning-the-vacancy) for the oriented evaluation, the circle $B_z$ on $E_z=\operatorname{Hom}(Fz,1)$, $m_z=\dim E_z$, $h_0=\operatorname{arcosh}(\max(2,\max_{z\ne1}\|B_z\|)/2)<h$ and $c_a=1-h_0/h>0$. Put
$$
 P_*=l_0(h),\quad
 \Delta=P_*-l_0(0),\quad B=P_*-l_1(0),\quad
 G=P_*-\max_{\nu\ne P_*,\ \nu\in\operatorname{spec}A_0(h)}
                                      \operatorname{Re}\nu .         \tag{3}
$$
All three margins depend on $M$. The letter $B$ without subscript is a scalar.

**Output PR93.2.** $\Delta,G>0$, and $\Delta=O_d(1/M)$. No sign assumption on $B$ is built into the model. If $B>0$, then $\Lambda=P_*$ is the simple joint top and the scaled joint gap is at least
$$
                       M\min\{c_a\Delta,B,G\}.                       \tag{4}
$$
With $B=0$ the joint top is still $\Lambda=P_*$, possibly degenerate.

**⟨1⟩1.** Each real-parameter matrix has simple positive Perron vectors after a scalar shift. Moreover $l_0$ is even, convex and analytic, with
$$
 0<\log(d/2)\, l_0''(0)\le\Delta
             \le M(1+3)\big(\cosh(2h/M)-1\big).                     \tag{5}
$$

**Proof.** A positive and negative letter with only zeros between can meet by hops and annihilate. Repeat until only identical occupied letters remain, which can move to any prescribed placement. The extremal all-equal words give one-dimensional blocks. This proves irreducibility. Apply PR88.1 steps 2–4 on the zero-total block. The cycle from zeros to alternating pairs and back still has seam exponent of modulus one. Every off-diagonal move changes exactly both letters on a unique link. The uniform gauge bound uses norm at most $1+3$ for the nonnegative off-diagonal part of the bond. The Jensen bound in (5) uses the loop identity in step 3 below and the derivative argument of PR88.3 step 4.

**⟨1⟩2.** At zero seam parameter $l_k(0)\le l_0(0)$ for even $k$, and $l_k(0)\le l_1(0)$ for odd $k$.

> **⟨2⟩1.** Start and end a cylinder with $|k|$ consecutive occupied sites, all carrying the sign of $k\ne0$, and vacancies elsewhere. Each occupied endpoint joins the opposite time boundary. Each such through curve has total tangent turn zero. Every closed occupied curve is contractible.
>
> **Proof.** In the expansion of PR88.2 step 1 the additional hop is a sloping occupied segment passing an empty position, with coefficient three. Omit the vacant lines. The occupied curves are disjoint, and the tag orients them. Endpoints on the same boundary all have the same directed sense, so cannot pair with one another. A through curve excludes a closed spatial winding. Lift the through curve to a strip with both terminal tangents vertical. Close on its far right by an outside arc, extending the endpoints vertically first. The resulting simple plane curve has the same total turn as for a straight vertical passage closed on that side. The exterior corners are the same, proving the zero turn. Hops can be smoothed with vertical terminal tangents and zero net turn.
>
> **⟨2⟩QED.** Reorient the through curves to a fixed assignment at the incoming positions of total zero or one according to parity. Their contributions remain one by ⟨2⟩1 and the turn weights of PR88.2 step 3. Closed curves keep their orientations. The outgoing assignment need not coincide with the incoming one. The map on oriented histories is injective, since all original through orientations are prescribed, and the unshifted scalar event weights are the same after a common positive diagonal shift. Bound the original diagonal heat entry by the sum over final assignments in the new block. Take large-time log slopes at fixed size, using Perron positivity. The case $k=0$ requires no comparison.

**⟨1⟩3.** With $r$ the number of purely spatial occupied loops, under the zero-total auxiliary trace law at $u=0$,
$$
     Z_0(t,u)/Z_0(t,0)=\mathbb E[(\cosh u)^r].
$$
The physical trace satisfies
$$
 \left|\operatorname{Tr}e^{tL_z}-
       Z_0(t,0)\,\mathbb E[1_{r>0}\operatorname{Tr}_{E_z}(B_z/2)^r]\right|
                    \le d_z d^M\sum_k Z_k(t,0).                     \tag{6}
$$
The all-vacancy pinned formulas of PR88 (4) hold with $A_0(u)$ and the full physical sums.

**Proof.** Use the expansions and turns of PR88.2 steps 1, 3–6. On a hop the letter keeps its sign and the seam factor is the exponential of its signed crossing. No vacancy curve is needed in this reading. For $r>0$ every occupied orientation has total tag zero since no loop has temporal winding. With a vacancy pin this also holds, and all directions are allowed in either case. For $r=0$ in the zero-total trace the signed spatial winding is zero by the parallel-slope argument. To bound physical $r=0$ terms use the **sum over all total tags**, so every geometry admits an assignment. The categorical trace after disk circles have been removed costs at most $d_z d^M$ as in PR88.2 step 6. This gives (6) without a staggered charge assumption. A purely spatial occupied loop can now be made by creating one pair, moving one endpoint through the remaining vacancies around the ring and annihilating the pair across the last link. Only the creation and annihilation use a cup or cap.

**⟨1⟩4.** Put $L_*=\max\{l_0(0),l_1(0)\}$. Then
$$
 P_*\le \Lambda\le\max\{P_*,L_*\},\qquad
 \Lambda_z\le\max\{l_0(h_0),L_*\}\quad(z\ne1).
$$
The eigenvalues of $L_1$ and $A_0(h)$ above real part $L_*$ coincide including algebraic multiplicities.

**Proof.** The all-vacancy matrix element in the unit equals its counterpart at $u=h$ by step 3 and $B_1=d$. Its growth rate gives the first lower bound. For the upper bounds use (6), step 2 and the circle norm estimate as in PR88.3 step 2. At the unit the difference from $Z_0(t,h)$ is $O_M(e^{tL_*})$, so the finite exponential sum argument of PR88.3 step 3 gives the matching.

**⟨1⟩QED.** Use step 1 with its Jensen comparison now justified by step 3. For $B>0$ the leading root lies above $L_*$, so is simple in the unit. Convexity gives $P_*-l_0(h_0)\ge c_a\Delta$. Step 4 then gives (4), and also the assertion at $B=0$.

## 3. A phase in an actual puncture

**Inputs.** Keep §2. Suppose $B_z$ has an eigenvalue $\beta\in[-2,2]$ and let $\theta=\arccos(\beta/2)$. Use the unit vector $v_z$ of that eigenvalue as in PR88.2. Alternatively suppose $a\subset Fz$ and the central twist of $z$ equals one.

**Output PR93.3.** In the first case $A_0(i\theta)$ is unitarily equivalent to a restriction of $L_z$ to a reducing subspace. In particular
$$
         \Lambda_z\ge l_0(0)-4M\big(1-\cos(2\pi/M)\big).             \tag{7}
$$
In the second case $\Lambda_z\ge l_1(0)$.

**⟨1⟩1.** For a word of individual directed hop, pair conversion or occupancy operators, apply it to the all-vacancy vector in the auxiliary system with twist $i\theta$, and apply the corresponding physical word to $v_z$. All pairwise scalar products agree.

**Proof.** For a scalar product concatenate the adjoint word and the other word. At imaginary parameter the seam conjugation is unitary, so adjoints use the same seam. The marked vacuum expansion of §2 step 3 now concerns just that specified sequence of events. Each disk circle gives $d$ and each spatial circle gives $e^{i\theta}+e^{-i\theta}=\beta$ after summing directions. In the physical pairing these are precisely the disk value and the eigenvalue on $v_z$. This uses the open evaluations on $E_z$ of PR88.2 step 5 and the symmetric zigzags. Mixed physical hops are the identity on the occupied leg. Linearity includes the actual bond.

**⟨1⟩2.** The auxiliary vectors in step 1 span the zero-total space.

> **⟨2⟩1.** Induct on the even number $2j$ of occupied positions. With none there is the all-vacancy vector. For a fixed placement with $2j>0$, the span contains each insertion of (1) of PR88 on two consecutive occupied positions in cyclic order, with every zero-total assignment on the other positions, including the seam phase for a pair crossing the cut.
>
> **Proof.** By induction start without this pair. Create an adjacent pair at the first two available sites along the empty arc between the specified positions, starting at its first endpoint. Move its second letter by successive hops up to the other endpoint. The only possible seam phase is $e^{i\theta s}$ on the second letter when that path, including the creation link, crosses the seam. The other positions have no role in these moves.
>
> **⟨2⟩2.** A zero-total vector on this placement orthogonal to all those insertions vanishes.
>
> **Proof.** List occupied positions linearly from the cut. For each adjacent pair in this list, the coefficient at $-,+$ must be $-\xi$ times the coefficient at $+,-$, by the two weights in PR88 (1). Adjacent swaps connect all balanced sign strings. If one coefficient is nonzero then all are, with moduli proportional to $\xi^{\#\text{ inversions}}$ counting a minus preceding a plus. Exchange a plus in first position with a minus in last position. The ratio of new modulus to old is $\xi^{2j-1}$. On this same pair in the opposite cyclic order the seam insertion requires $\xi^{-1}$ since its phases have modulus one. This contradicts $\xi>1$.
>
> **⟨2⟩QED.** Induction over placements and linear combinations proves the spanning claim.

**⟨1⟩3.** The inclusion and (7) hold.

**Proof.** By steps 1–2 the word correspondence is a well-defined isometry on the whole auxiliary zero-total space. Left multiplication by each local operator intertwines, so the range reduces the Hermitian sum. Distribute the imaginary seam by the unitary version of the gauge in PR88.1 step 4. On the real zero-seam Perron vector the expectation then has the cosine of each distributed phase. Their arguments have absolute value at most $2\pi/M$. The local nonnegative off-diagonal matrix has norm at most four, giving (7) by the variational principle.

**⟨1⟩4.** In the second case the physical top is at least $l_1(0)$.

**Proof.** Pin a unit vector of $\operatorname{Hom}(Fz,a)$ at one position, the others vacant. Use the same endpoints in the auxiliary system with the single tag $+$. There is one occupied through curve and all closed occupied curves are contractible. The through weight in the auxiliary matrix element is one by §2 step 2. In the physical one the only possible change is an integer number of turns of this single occupied strand round the puncture. Straighten the through path in its relative winding class by the unit recut and spherical moves of [A52.1 step 1](../turned-ring.md#1-changing-the-direction-of-the-trace). This gives a power of the one-strand bend of A1 item 4, trivial by the twist hypothesis. All disk factors agree. The two diagonal heat entries are equal, and the auxiliary one has rate $l_1(0)$ by positivity.

**⟨1⟩QED.** Apply steps 3–4. In the first case the isometry uses the algebra of local moves on the vacuum vector. It does not require the vacuum vector to overlap every eigenvector of the single sum.

## 4. The Haagerup test

**Inputs.** Take $a=\rho$ in $\mathcal H_3$ as in [PR87.4](vacancy-chain.md#4-a-generating-charge-for-the-haagerup-chain). Use the circle calculations of [PR88.4 step 4](vacancy-flux.md#4-two-scalar-gaps) and the simple generator $b$ of [L26 §3](../central-blocks.md#3-haagerup). Use all sizes of §1.

**Output PR93.4.** The joint heat maximum is exactly $\max\{P_*,l_1(0)\}$. If $B\ge0$, all $D_M$ are nonnegative and the generator satisfies
$$
          0\le \Lambda-\Lambda_b\le
                    \Delta+4M\big(1-\cos(2\pi/M)\big)=O(1/M).
$$
If $B\le0$, the $b$ sector attains the joint maximum and the simple unit ground with a positive joint gap fails. In particular the joint gap of PR1 holds uniformly if and only if
$$
       \liminf M\Delta>0,\qquad \liminf M B>0,\qquad \liminf M G>0   \tag{8}
$$
on the scheduled sizes.

**⟨1⟩1.** Both cases of §3 apply in $b$.

**Proof.** The circle is $-1/d$ by PR88.4. Both $1$ and $\rho$ occur in $Fb$ by [HJ10 §2](../haagerup-overlap.md#2-a-small-crossing-table). Its twist is one by applying A1 item 4 to a nonzero map $Fb\to1$, since the bend past the tensor unit is the identity. Thus $\Lambda_b\ge l_1(0)$ as well as (7). Together with §2 step 4 and $\Delta>0$ this gives the joint maximum, the asserted sign cases and the upper bound by (5).

**⟨1⟩2.** The uniform joint gap forces the first two bounds of (8).

**Proof.** If the scaled gap is at least $g>0$ then step 1 gives $B\ge g/M$ and $\Lambda=P_*$. A nonunit puncture has a positive circle eigenvalue $1$ by PR88.4 step 4. Apply the pinned formula in §2 step 3 there. The proof of PR88.4 step 2 with $b_+=1$ gives $\Lambda-\Lambda_z\le \Delta+\log(2) l_0''(0)$ for that puncture, since the auxiliary pinned rate and derivative use the irreducible zero-total block. Use (5) and the gap $g$.

**⟨1⟩3.** The third bound follows under the same hypothesis.

**Proof.** When $G<\min\{\Delta,B\}$, the corresponding tilted eigenvalue has real part above $L_*$ and occurs as a real physical unit excitation by §2 step 4. Thus $M G\ge g$. Otherwise use step 2.

**⟨1⟩QED.** Use steps 1–3 for necessity and (4) for sufficiency. Since $b^2$ contains every central simple, the bounded-generator clause follows on a passing gap schedule. No conclusion that every puncture has a bounded bottom is used here.

**Open.** The three limits in (8) are unproved. The two-corner winding evades a count requiring one suppressed cup event per link. It gives no size-uniform probability for such a winding. The lack of a positive turn also leaves the common heat bound, (I), (II) and (III) of PR1 to be proved by other means.
