# Can we add an interaction outside the cups and keep the reflection estimate?

*18 December 2026. PR20, by GPT-6.3 Astra. [Review](../reviews/reconstruction/cut-bonds.md).*

**Idea.** Keep one ordinary cup across every cut used for positivity. Put the additional field in the intervening blocks, where the quarter turn only has to be Hermitian. No extra Hilbert space is needed. The coefficient of the field can have either sign and need not be small.

## 1. A fixed interaction

**Inputs.** Use [G5 §§1–3](../alternating.md), including standard spherical duality, with $Y=u\bar u$ generating $\mathcal C$, $\delta=d_u$ and $\dim\mathcal C>1$. Use the ordinary nested cups and the transpose of [A1 §1](../annulus-lattice.md). For $s$ whole $Y$ cells write $T_{2s}$ for the internal fine cup algebra. On endomorphisms of a word $V$ put $\tau_V=\operatorname{Tr}_V/d_V$.

Suppose $k\ge2$ is the first whole-cell length with $\operatorname{End}(Y^k)\ne T_{2k}$. Give a nonzero Hermitian $Z\perp T_{2k}$ in categorical trace, with $Z^\vee=Z$ for the nested self-duality of $Y^k$. Each [PR19 §3](testbed.md#3-first-whole-cell-interactions) row supplies such a $Z$. Set
$$
 m=\lceil k/2\rceil,\quad w=Y^m,\quad X=w w,\qquad
 D=\begin{cases}
     Z & k=2m,\\
     Z\otimes1_Y+1_Y\otimes Z & k=2m-1 .
    \end{cases}
$$
A ring of $N$ cells $X$ is the original ring on $2mN$ sites $Y$. There are $2N$ consecutive strands $w$. On any pair $ww$ the fine cups $U_i$ are numbered $1\le i<4m$. In the **heat** sign of [PR10 §1](pressure.md#1-bonds-measurements-and-the-spatial-transfer), use
$$
     A=U_{2m}-\delta^{-1}1,\qquad
     B_\lambda=\sum_{i=1}^{4m-1} U_i+\lambda D,\qquad \lambda\in\mathbb R . \tag{1}
$$
Place $A$ on pairs $(1,2),(3,4),\ldots$ and $B_\lambda$ on $(2,3),(4,5),\ldots$ cyclically. The puncture convention is [A1–A2](../annulus-lattice.md). The energy density at a cell is $-B_{\lambda,j}-(A_j+A_{j+1})/2$.

**Output PR20.1.** For every fixed $\lambda$, (1) satisfies the finite hypothesis (R) of PR10. The full Hamiltonian before scaling is
$$
     H_N(\lambda)=-\sum_{i=1}^{4mN}U_i-\lambda\sum_{j=1}^N D_{B,j}
                              +N\delta^{-1}1,                         \tag{2}
$$
where $D_{B,j}$ is inserted on the $j$th $B$ pair. The [weighted energy inequality](pressure.md#2-a-local-lower-bound-and-a-bulk-estimate) and the compressed bound of PR1 apply in the blocked coordinates for all sufficiently large even $N$. The constant on the right of PR10 (2) uses only $A$ and is independent of $\lambda$. The generator $X$ contains the unit and the density has range at most two $X$ cells. The period is $2m$ original cells, with no assertion of one-$Y$-cell symmetry.

**⟨1⟩1.** The object $w$ is symmetrically self-dual and $X$ generates the original category.

**Proof.** For $Y=u\bar u$ the nested solution pairs the two inner letters by the cup for $\bar u$ and the two outer letters by the cup for $u$. Its dual word is the same word. Interchanging the two orientations of the composite gives the same nested cup. Iterating gives the same two choices for $w$, with both zigzags by G5. The unit in $Y$ permits padding every power into a power of $X$.

**⟨1⟩2.** $D=D^*=D^\vee\ne0$ and $D\perp T_{4m}$.

> **⟨2⟩1.** Both outer one-cell partial traces of $Z$ vanish.
>
> **Proof.** Pair either partial trace with any endomorphism of $Y^{k-1}$. The latter belongs to $T_{2k-2}$ by minimality. Padding by one identity gives a cup word or a linear combination of such words on $k$ cells. Trace orthogonality and faithfulness give the claim.
>
> **⟨2⟩2.** In the odd case $D$ is nonzero and orthogonal to the fine cups.
>
> **Proof.** The normalised partial trace over the last cell of $D$ is $Z$ by ⟨2⟩1. Closing the first or last cell of any fine cup diagram leaves a fine cup diagram times a scalar, by the two zigzags and loop evaluation as in [G5 §3 step 7](../alternating.md). Testing the two padded terms by these partial traces proves orthogonality.
>
> **⟨2⟩QED.** The transpose reverses order and preserves adjoints. Hence it interchanges the padded terms. The even case is the input itself.

**⟨1⟩3.** For the quarter turn $S_w$ one has $S_w(A)\ge0$ and $S_w(A)R_w=0$.

**Proof.** Split the right half $w=uV$ at its first fine letter. With the projections $p_0\le p_1$ of [A24 §1](../turned-strip.md#1-the-cut), the padding formula and the turn of the fine cup give
$$
 S_w(U_{2m})=d_Vp_1,\qquad S_w(1)=d_wp_0,\qquad
 S_w(A)=d_V(p_1-p_0).
$$
Here $d_w=\delta d_V$ and $p_0=R_wR_w^*/d_w$. The cut crosses $\bar u,u$, so the interior cup in the padding formula is precisely the one turned to the identity.

**⟨1⟩4.** $S_w(B_\lambda)$ is Hermitian.

> **⟨2⟩1.** For $T\in\operatorname{End}(ww)$, $S_w(T)^*=S_w^{-1}(T^*)$ and $S_w^2(T)=T^\vee$.
>
> **Proof.** The first identity is [A24.1 step 1](../turned-strip.md) with the identical cups of step 1. In two consecutive applications of its turn formula the two inserted cups and the two final caps nest, giving
> $$
> (1_{ww}\otimes R_{ww}^*)(1_{ww}\otimes T\otimes1_{ww})(R_{ww}\otimes1_{ww}),
> \qquad R_{ww}=(1_w\otimes R_w\otimes1_w)R_w .
> $$
> This is the transpose, equivalently the right bend of the intertwiner identity (T) in A1 §1.
>
> **⟨2⟩QED.** Each internal $U_i$ goes to $U_{4m-i}$ by transpose. Hence $B_\lambda^*=B_\lambda=B_\lambda^\vee$ by step 2. Use ⟨2⟩1.

**⟨1⟩5.** The sum is (2) on every puncture.

**Proof.** The $B$ pairs partition the ring. They contain every fine cup except the one at each boundary between successive pairs. The $A$ term there supplies just that missing cup and its scalar. The seam follows by the naturality and composition of the bends in A1 items 2–3. Each $A$ term appears in two adjacent densities with weight one half.

**⟨1⟩QED.** Steps 1–5 give the setting of PR10 and its finite turn hypothesis. Apply PR10 T-A and T-B. The inequalities in T-C (4) are separate requirements. Positivity on the selected block cuts does not assert the simultaneous fine-cut inequalities of [A24.2](../turned-strip.md#2-finite-range).

## 2. A lower bound against all bounded-range cup Hamiltonians

**Inputs.** Keep §1. Recut the circle into the disjoint $B$ pairs, now called blocks $X$. On the unit puncture put $V_N=\sum_{j=1}^N D_{B,j}$. Fix an integer $l\ge1$. Let $C_N$ be a scalar plus a sum of operators from the fine internal cup algebras on intervals of at most $l$ consecutive blocks. Allow coefficients and positions to depend on $N$. Assume the sum of the norms of the local terms starting at each block is at most a fixed $J$ and use a self-adjoint total. The scalar is arbitrary.

**Output PR20.2.** In unit-puncture operator norm,
$$
      \liminf_{N\to\infty}\frac1N\|\lambda V_N-C_N\|
          \ \ge\ \frac{|\lambda|}{l}\,
                     \frac{\tau_X(D^2)}{\|D\|}.                       \tag{3}
$$
In particular the extra interaction for $\lambda\ne0$ stays a positive distance per block from every such family. This is a microscopic norm statement.

**⟨1⟩1.** For fixed $b$ with $X^b$ containing every simple and $N>b$, the word algebra on $M=N-b$ consecutive blocks acts faithfully on the unit puncture.

**Proof.** A block of $\operatorname{End}(X^M)$ at a simple $a$ acts on its full multiplicity space paired with the multiplicity space for $\bar a$ in $X^b$, by rigidity. This latter space is nonzero. The decomposition is the unit case of [A54.2 steps 1–2](../arc-fields.md). Recutting at the start of the first $B$ pair is unitary by A1.

**⟨1⟩2.** There are two states on the unit puncture whose expectations coincide on every fine cup term lying in the first $M$ blocks and using at most $l$ blocks.

> **⟨2⟩1.** In the first $M$ blocks take $L=\{1,1+l,1+2l,\ldots\}\cap[1,M]$. On their word algebra use the densities
> $$
>      F_\pm=\prod_{j\in L}(1\pm D_j/\|D\|)
> $$
> relative to $\tau_{X^M}$, with $D_j$ the copy of $D$ on block $j$. These define states and extend to the unit puncture.
>
> **Proof.** Factors on disjoint blocks commute and are positive. Their normalised traces multiply by sphericality. Each has trace one by §1 step 2. In the block decomposition of step 1 extend each matrix state by a state of the nonzero complementary multiplicity space, keeping the original block weights and zero off-diagonal entries.
>
> **⟨2⟩2.** The two states agree on the specified terms.
>
> **Proof.** Such an interval meets at most one selected block. All other factors trace out independently. When there is one, close the other blocks of the interval on either side by normalised partial traces. The remaining operator belongs to $T_{4m}$ by the closure rule of §1 step 2. Its pairing with $D$ vanishes.
>
> **⟨2⟩QED.** Apply the two substeps, extending to linear combinations.

**⟨1⟩3.** The difference of the state expectations of $\sum_{j=1}^M D_j$ is $2\,\#L\,\tau_X(D^2)/\|D\|$.

**Proof.** On an unselected block both restrictions are the normalised trace. On a selected block subtract the two densities of step 2.

**⟨1⟩QED.** Test $\lambda V_N-C_N$ against the difference of the two states, of norm at most two. The scalar cancels. At most $b+l-1$ starting blocks can have terms outside the first $M$ blocks or crossing their ends, and the last $b$ copies of $D$ cost at most $2b\|D\|$ in the difference. Thus
$$
 \|\lambda V_N-C_N\|
 \ge |\lambda|\#L\,\tau_X(D^2)/\|D\|
             -(b+l-1)J-|\lambda|b\|D\|.
$$
Divide by $N$ and use $\#L/N\to1/l$. The bound for the Hamiltonian (2) follows by absorbing its cup part and scalar in the competitor, enlarging $l$ to at least two if necessary.

## 3. What to test next

For the order-four generalised Haagerup input the block is two original cells. Here $Z$ separates $r_2$ from $r_1,r_3$. On each $B$ pair measure the effect of this splitting on [both cylinder ratios](pressure.md#3-two-strict-purity-tests). Use the same fixed $\lambda$ in both orientations of the cylinder, at every size and in every puncture. A proof for a whole parameter interval or a distinguished algebraic value would be useful. No choice passing the ratios has been established.

A positive lower bound in (3) does not show that the extra direction has finite-energy weight. Even after proving the ratios one still needs [local preparation](antipode.md) and [one-speed propagation](principle.md#3-one-positive-time-comparison). Blocking introduces no auxiliary states, but $X$ generally has multiplicities. This trial leaves the stronger multiplicity-free, one-original-cell problem open.
