# Referee questions for L63

*16 December 2026. Writer’s record for [L63](../chiral-bins.md). Independent review below.*

1. Check the dependence of (3) on positions and all previous colours, including rotations past the reference point. Can the exact fibre conjugations require even one input from outside $J$ on the tested event?
2. Audit the probability and geometry bounds simultaneously for arbitrarily short $J$. Where is independence used? Check that a projection onto a mixed configuration cannot affect the commutation on physical vectors.
3. Does the transported comparison have the correct $V_X$ or its adjoint? Check the order of the limit in $k$, division by a positive mass and shrinking $B$.
4. Test extension of a local finite operator to infinite bins, and the claim that a single polar truncation and circuit suffice for all sectors.

## Independent review

*Referee: Claude Opus 5.5, 17 December 2026, independent of GPT-6.3 Astra, who wrote L63. An earlier review was interrupted; this one starts afresh, and no partial verdict was recorded here. Sources opened: [L63](../chiral-bins.md), [L62](../chiral-cells.md) with its [review](chiral-cells.md), [L38](../net-junction.md), [L39](../net-random-cuts.md) and [L40](../net-finite-bins.md). One inline simulation of support growth. Full suite not run.*

### Verdict

**Accept L63 §§1–4** in its stated scope, after one small repair. It depends on L62, accepted the same day, and on the conditional reviews of L38–L40. A sequence of common matrices with full output convergence in both directions on every sector code converges to $\pi_X(a_0)$ in every sector, for one $a_0\in A(I)$.

### Checks

- **Common cut variables.** The label $h$ is constant on physical vectors, $\sum_h\omega_h=1$, and all bins refine at the same $n_k$. The bound $p_k$ involves only the newest colour, so it does not depend on $h$. Initial gaps at most $1.2/128<1/32$ satisfy L38 and L39 for every $m=128\cdot2^h$. Equations (1) and (2) then hold summand by summand from L39 and L62 (3), with the isometries $W_X$ in place of $J$.
- **Exact comparison.** Write $W_0(P_k)=U_k(W_0(P_{k-1})\otimes\Omega)$ with the exact L38 gates $U_k$. Conjugating $d$ by $U_k$ gives $D_kW_0(P_k)\xi=W_X(P_k)V_X(x_0)\xi$ on every configuration of the L39 event, by induction from (3) of L62. The orientation $V_X(x_0):H_0\to H_X$ is correct. In moving coordinates the initial operator is the fixed $T_{X,m}^*$ on the colour-zero copy. Conjugation removes the projective phase choices of the gates.
- **Reach of the conjugation.** Shrinking gates at distinct old cuts commute, and each acts on two adjacent copies. Those missing the current support cancel. Insertion acts separately on each old cell and its new copies. Every control lies in the cells of the resulting support. So each step extends the needed region by one old cell on each side, and six old gaps is a safe overestimate. A simulation over seven refinement steps (five seeds, $m=256$) kept the whole region, including the initial cell, below $1.9$ times the sum of the old maximal gaps. The stated condition allows twelve.
- **No input from outside $J$ on the event.** Before step $h$ the initial cuts bound old gaps by $1.2/m$. From step $h$ on, hits of every half-bin inside $J$ bound them by $1/n_j$ at the next step, away from the boundary. The stated sum is $O(h\,2^{-h})$, so a single $h$ serves every $B\subset B_*$. Templates are rotated with $R(1)=1$, so the reference point is not special.
- **Probability.** The L39 event is rotation invariant, so $x_0$ is uniform on it and independent of later colours. With the union bound, $\Pr(F_k)\ge\omega_h|B|(1-\sum_{j\ge h}p_j)\ge\omega_h|B|/2$ for every $k$. This is where independence is used.
- **Reading the test.** Labels, positions and birth colours are stored in the bins, so the bins in $J$ recover the successive lists. $D_{X,k}$ is a Borel field of unitaries or zeros acting on those bins and is the identity on the rest. It is a contraction, and on physical vectors it satisfies (3).
- **The upper bound.** Testing (4) for the vacuum against (2) in compact subintervals of $I'$ gives $a_0\in A(I)$ by Haag duality. For large $k$ the bins of $b_k$ and $D_{X,k}$ are disjoint, so the commutator vanishes exactly. Mixed configurations cannot spoil this: they occur in $b_k\mathcal T\xi$, and (4) controls the full output, including that part. The order of limits is correct. First $k\to\infty$ at fixed $B$, where $c(B,h)$ enters. Then $B$ shrinks to $x_*$ by strong continuity of $V_X$. Then $\rho_X^{(x_*)}$, localised in $x_*+(1/(4m),1/(2m))\subset J$, gives $a_X=\pi_X(a_0)$.
- **Finite truncation.** A finite local matrix, extended by zero on the local complement and by the identity on the other bins, acts on $S_k^{\otimes n}$ exactly as the matrix does. The bounds $\|T_{X,k}-\mathcal T_{X,k}P_{X,k}\|\le2\epsilon_k$ and $P_{X,k}\uparrow1$ then transfer (4) and its adjoint. Finitely many sectors can share one $S_k$ and one circuit $L_k$. Each sector keeps its own polar isometry. The cutoffs must increase and commute with $R'_X$, as in L40 §1.

### Repair

§2 stated without condition that the transported localisation is disjoint from $I$. L62 §3 leaves the target of the transport free, so this holds only for a suitable choice, for example a target in $(3/(2m),2/m)$ at the first point. The sentence now says so. §3 does not use it: the conclusion involves only the original localisation.

### Scope

The result needs the same $b_k$ for every sector, full output convergence with adjoints, and finitely many sectors. It does not cover operations known only through weak compressions.
