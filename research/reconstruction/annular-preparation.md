# Can occasional agreement across an annulus control quantum measurements?

*19 December 2026. PR43, by GPT-6.3 Astra. Proposed proof.*

A slit in a time row leaves two kinds of boundary data. There are the two sides of the slit and there are the distant pins of the remaining row. Conditioning on those pins may badly distort crossings. We count successful annuli **before** conditioning. To use the count it suffices to pay for agreement of the two inner boundaries at a fraction of the conditional success probability in the first system. The fraction can depend on the annulus. This gives a test on finite shells with an explicit composition law.

## 1. Inward transitions

**Inputs.** Let $X$ and $Y$ have two finite probability laws. First fix data in both, called pins, of positive marginal probability. In both systems reveal the outside first, then $L$ concentric shells inward, leaving a core. Use a boundary thick enough for the following Markov property. Given each revealed history, the conditional law of the unrevealed interior depends only on the current boundary state and the interior pins. The two systems have the same interior weights and the same pins there. In particular matching boundary states give identical interior laws. Hard constraints and auxiliary random choices on a shell are allowed. All transition laws below integrate over the unexposed core.

On shell $i$ let $G_i$ be a success event of the first system decided by the end of that shell. Let $K_i(x,\cdot)$ be the inner boundary distribution given the preceding outer boundary $x$, and $q_i$ the conditional probability of $G_i$ given the full preceding first history. Use $K'_i(y,\cdot)$ in the second system. Suppose that for each feasible pair of histories, with $0\le \lambda_i\le1$ deterministic,
$$
  \sum_z \min\{K_i(x,z),K'_i(y,z)\}\ \ge\ \lambda_i q_i .               \tag{1}
$$
This is a finite comparison of boundary partition sums. For example, one can sum the two fillings separately at each fixed inner boundary and normalise each list. No hypothesis is made on $\inf q_i$.

**Output PR43.1.** With $a=\log 2$ and $H=\sum_{i=1}^L\lambda_i1_{G_i}$, the total variation distance of the two conditional core laws is at most
$$
                2e^{-at/2}+\Pr_X(H<t)\qquad(t>0).                     \tag{2}
$$
Here and in this formula the first law has its specified pins. The bound also holds when one or both systems have no pins.

**⟨1⟩1.** Couple the interior exactly after the first boundary match. Until then, at each step couple the two inner boundaries by matching their pointwise minimum. Complete the rest of the two shell histories conditionally. If $D_i$ means no match through step $i$ and $A_i=\sum_{j\le i}\lambda_j q_j$, then $\mathbb E[1_{D_L}e^{A_L}]\le1$.

**Proof.** Each system has its own conditional law given even the joint past, by the construction. Start with any coupling of exterior data. Before a match the conditional failure probability is at most $1-\lambda_i q_i$ by (1). Multiply by $e^{\lambda_i q_i}$ and iterate, starting with $A_0=0$.

**⟨1⟩2.** $\mathbb E[e^{a H-A_L}]\le1$.

**Proof.** Given the joint past the expected exponential of the next success increment is $1+(2^{\lambda_i}-1)q_i\le1+\lambda_i q_i\le e^{\lambda_i q_i}$ by convexity. This remains true after a match. Iterate.

**⟨1⟩QED.** The distance is at most $\Pr(D_L)$. For $A_L\ge at/2$ use step 1. For $A_L<at/2$ and $H\ge t$ use step 2. The remaining event has the first marginal probability in (2).

## 2. From shells to matrices

**Inputs.** On a finite ring of $n$ cells let $L_n$ be a real symmetric heat generator. Use nonnegative mesh weights with two distinguished rows $x,y$ at times $0,T/2$ in a time circle of length $T>0$. At fixed $n,T$ suppose their joint law converges as the mesh tends to zero to
$$
                 p_T(x,y)=\frac{(e^{T L_n/2})_{xy}^2}{\operatorname{Tr}e^{T L_n}},
            \qquad e^{T L_n/2}\text{ entrywise nonnegative}.           \tag{3}
$$
Use the same construction at $jT$ with the same mesh spacing, $j\ge1$ integral. Assume a simple top eigenvalue. Let $x=(u,z)$ with $u$ the interior of a segment of $k$ cells and $z$ its exterior. An allowed contraction acts by $B_\partial$ on $u$ at fixed $z$, with the block and its domain specified by the endpoint data $\partial$ in $z$. This includes the full tensor spin algebra with empty endpoint data, and the full height matrices of [A84 §1](../height-vacuum.md).

In common planar patches around this segment take two disjoint lists of shells with the following uses of §1 at each sufficiently fine mesh.

1. With no pins the outer list leaves a core containing a collar of the row $z$, including $\partial$.
2. With pins $(z,y)$ in each system the inner list surrounds $u$. Its patches miss the opposite rows and meet the exterior of the slit only in the collar. Use (1) for all pin pairs agreeing on the collar. In either list the first system is the $T$ system. Success events are the same functions of first histories before and after conditioning, allowing the same auxiliary choices with their conditional laws.

For each list $i=o,h$ use the **unpinned** $T$ law for
$$
      e_i=2e^{-a t_i/2}+\limsup_{\rm mesh}\Pr_T(H_i<t_i)
$$
with $t_i>0$ and the same $\lambda$'s as in (1). Require the bounds uniformly in $j$, with mesh limits first at fixed $n,T,j$. Denote by $\omega_T$ the normalised $e^{T L_n}$ state.

**Output PR43.2.** Uniformly on the indicated contractions,
$$
                |\omega_T(B)-\omega_\infty(B)|
                    \le 2 e_o+2\sqrt{2 e_h}.                         \tag{4}
$$
In particular at $T=bn$ for fixed $b>0$, thresholds tending to infinity and vanishing lower tails on every sequence $k=o(n)$ suffice for the shrinking test. With the other hypotheses of [PR11 W3](windows.md#3-the-vanishing-window-test), this proves [PR1 (I)](principle.md#2-a-criterion-for-any-unitary-input) and [PR13 (1)](antipode.md) when applied to the unit words or the full ordinary closed heights.

**⟨1⟩1.** The mesh pin laws can be coupled so that the upper limit of the collar mismatch probability is at most $e_o$.

**Proof.** Use PR43.1 for the outer list, restrict to the collar and then fill the pins conditionally.

**⟨1⟩2.** On this coupling the upper limit of the expected conditional total variation distance for $u$, multiplied inside the expectation by the collar agreement indicator, is at most $e_h$.

**Proof.** For every matched pin pair apply PR43.1 to the inner list. In the first-law failure term drop the indicator after the bound and average over the exact first pin marginal. This restores the unpinned law. No corresponding estimate is needed in the second torus.

**⟨1⟩3.** For pins $b'=(z,y)$ of positive mass use $v_{b'}(u)=\sqrt{p_T(u\mid b')}$. Then
$$
         \omega_T(B)=\sum_{b'} p_T(b')\langle v_{b'},B_\partial v_{b'}\rangle .
$$

**Proof.** Insert the two half heats on either side of $B$ and expand in the row basis as in A84.1 step 2. The square roots recover the actual amplitudes by (3). The expression formed first with mesh probabilities converges to this one because each weighted summand is quadratic in the square roots of joint probabilities, including at a vanishing pin mass.

**⟨1⟩QED.** The expense of a mismatched collar is at most two. Otherwise both matrices coincide and the change is at most twice the norm distance of the conditional vectors. Its square before the factor two is at most twice the conditional total variation by the scalar square-root inequality. Apply Cauchy–Schwarz and steps 1–3, then let $j\to\infty$ at fixed $n,T$. Simplicity gives (4). The cited implication uses W3, [PR3 M2](overlap.md) and PR13 under their stated hypotheses.

## 3. A check on critical spin rings

**Inputs.** Fix $m\ge1$ and positive rates $r_c$, $1\le c\le m$. The spin at each of $n$ sites is a binary $m$-tuple. With $X,Z$ the bit flip and the diagonal sign, take
$$
         L_n=\sum_{j,c}r_c(X_{j,c}+ Z_{j,c}Z_{j+1,c})                 \tag{5}
$$
on the periodic ring. Use the buffered crossing input [A44 §1 (R)](../critical-rectangles.md) at $d=\sqrt2$ as in [A83 §2](../height-shielding.md), available under [A49.2](../crossing-source.md). The number of layers and their rates are fixed.

**Output PR43.3.** For some $C,\gamma>0$ independent of $n,T,k$,
$$
       |\omega_T(B)-\omega_\infty(B)|
          \le C\left(\frac{k+1}{\min(n,T)}\right)^\gamma            \tag{6}
$$
for the whole operator ball on $k<n$ consecutive sites. We verify (1) and the counts in §2. For products use a separate comparison per layer.

**⟨1⟩1.** Each layer has the unpinned mesh of A83 on the three-vertex path, with one colour forced to the middle vertex.

**Proof.** Choose the base colour forced and put the two leaves at the spin positions. The Perron vector is $(1,\sqrt2,1)$. By [G5 item 3](../alternating.md) the two backtracks are $(1+X)/\sqrt2$ and $(1+ZZ)/\sqrt2$. Thus the time for the cup sum is $T'=\sqrt2 r_c T$ up to an irrelevant scalar in the generator. [A84.1 step 1](../height-vacuum.md) gives (3) and [G4](../graph-circle.md) gives simplicity.

**⟨1⟩2.** Use disjoint square shells of fixed ratio with room inside each for two separated annuli of ratios bounded by a fixed constant. Declare success if within the first annulus a circuit of one leaf and within the second a circuit of the other leaf surround the inner square. Then (1) holds with $\lambda=1$.

**Proof.** Reveal from the exterior with a one-face boundary layer, putting the next boundary of the unexposed core strictly inside the two circuits. Products of face weights with common pins have the required Markov property. Apply A83.1 to the inner boundary as the tested set with the preceding exterior fixed. Its total variation estimate bounds the failure of matching by $1-q_i$. This uses the arbitrary common pins clause of A83.1.

**⟨1⟩3.** In $l$ such shells the unpinned probability of fewer than $c_1l$ successes has mesh upper limit at most $C_1e^{-c_2 l}$ for positive constants independent of the scales, provided all radii exceed a fixed threshold and the outer radius is at most $\min(n,T')/16$.

> **⟨2⟩1.** One can take a fixed shell ratio so that in the blue random-cluster law of A83.2 each shell has conditional probability at least $p>0$ of a specified pattern of circuits given its exterior.
>
> **Proof.** Use two groups of four alternating bond circuits ending in the leaf colour, one in each of the reserved annuli, exactly as in A83.2 step 3. Use radii separated by factors of eight, reserve a factor of eight on both sides and increase the shell ratio for rounding. Condition first outside the shell, then on the exterior of the other group, using the lower bound uniform in exterior wiring. These estimates hold for each fixed collection on sufficiently fine meshes.
>
> **⟨2⟩2.** Except with probability exponentially small in $l$, at least $pl/2$ shells have the bond pattern, also in the bond marginal of the height law.
>
> **Proof.** For the count $M$ in the blue law, $\mathbb E e^{-sM}\le(1-p(1-e^{-s}))^l$ at $s>0$ by successive conditioning. Multiply by $e^{spl/2}$ and take $s$ small enough to make the base less than one. Use the bounded density in A83.2 step 1 for the transfer to the height law.
>
> **⟨2⟩3.** Conditional on all bonds, in the $M$ selected shells the probability of fewer than $\eta M/2$ height successes is exponentially small in $M$ for a fixed $\eta>0$.
>
> **Proof.** Choose the circuits by the bonds alone. The terminal labels of each pair of groups meet both specifications with conditional probability at least $\eta$ given preceding selected labels, by the inward Markov transitions of A83.2 steps 2 and 4. Each group supplies at least three transitions of compatible parity. Apply the exponential moment argument of ⟨2⟩2 to the count of these label pairs.
>
> **⟨2⟩QED.** Use $c_1=p\eta/4$ and the two failure bounds. Selected height circuits are sufficient, and success itself is decided by the heights of the shell.

**⟨1⟩4.** For one layer (6) holds.

**Proof.** Use inner radius $r=k+r_0+5$ with the threshold of step 3, outer radius $R=\min(n,T')/16$ and collar radius $s=\sqrt{rR}$. For $8s<R$ use shells between $r$ and $s/2$ and between $2s$ and $R$ as in the two patches of A84.1 step 3, omitting partial shells. Each list has length $l\ge c_3\log(R/r)-C_3$. Use $t=c_1l$ in (4) for nonempty lists. Step 3 gives a positive power, and the trivial bound two covers the other ratios.

**⟨1⟩QED.** The ground and heat restrictions to the segment are tensor products. Expand their difference by changing one layer at a time and use multiplicativity of trace norm on each term. Sum the fixed number of bounds from step 4, absorbing rates in $C$. This applies to entangled measurements.

## 4. A fixed arc in the presence of twists

**Inputs.** In (5) let $r_c=1$. Take all large even $n$ and a fixed finite set $D$ of signed permutations of the $m$ bits, containing the identity $1$. Denote by $L_{d,n}$ the generator with convention $x_{j+n}=d x_j$ at seam $d$. Take
$$
     f=4m/\pi,\qquad \Lambda_n=2m\csc(\pi/(2n)),\qquad
     D_{d,n}=n(\Lambda_n-L_{d,n}).
$$
A spin matrix on an unwrapped segment acts identically in all copies, with the seam put outside that chart. Write $\Omega_n$ for the periodic ground. Use the crossing input of §3, the signed-cycle calculation [F11.1 step 4, F11.2 (4)](../cube-rings.md), [F7.1](../ising-punctures.md), and the ordered comparison, locality and implementation results [L83 §§2–3](../local-time-limit.md), [L78 §§1–3](../local-reconstruction.md). We use the arguments of [PR11 W1–W3](windows.md) with an ordinary spin transfer verified below.

**Output PR43.4.** For every fixed proper arc, every fixed $K<\infty$ and all spin effects $A_n$ supported there,
$$
  \langle\Omega_n,A_n\Omega_n\rangle\to0
  \quad\Longrightarrow\quad
  \max_{d\in D}\|1_{[0,K]}(D_{d,n}) A_n 1_{[0,K]}(D_{d,n})\|\to0.      \tag{7}
$$
This includes arbitrary permutations, repeated cycle lengths and either sign around a cycle. The test only uses (6) on the periodic ring.

**⟨1⟩1.** There is an eventual uniform gap above the simple periodic ground on the direct sum, and $\log\sum_d\operatorname{Tr}e^{-sD_{d,n}}\le C/s$ for $0<s\le1$.

**Proof.** Unfold a signed cycle of length $l$ into one run of $ln$ spins as in F11.1. In units $D_{d,n}/(4\pi)$ use the nonnegative asymptotic offset $(l-l^{-1})/24+O_m(n^{-2})$ of F11.2 (4), identically zero for $l=1$. Each run adds the F7.1 energy divided by $l$. A negative cycle excludes the zero-energy even Neveu–Schwarz vacuum by [F6.1 step 2](../ising-selection.md). All other states have either a positive Ramond offset bounded below or an occupied positive frequency of energy at least $2p/(\pi l)$ for half-integer or integer $p>0$, by the sine bound in F7.1. For the heat sum forget parity, include the two zero-mode choices, and bound each of the two branches by $\prod_{j\ge1}(1+e^{-c s j})$ for some $c>0$ depending only on $m$. The logarithm is bounded by the geometric series. The identity seam has a single ground by the parity constraint.

**⟨1⟩2.** For $T=yn$, $y>0$ fixed, set $F_d^l(A)=e^{-Tf l}\operatorname{Tr}(e^{T L_{d,l}} A)$. For $0<\alpha<1$ there are $C,c>0$ independent of $n,d$ and of the effect $A$ supported on at most $\alpha n$ consecutive sites, with
$$
                  F_d^n(A)\le C F_1^{20n}(A)^c .                    \tag{8}
$$

> **⟨2⟩1.** On $M$ time rows put $h=T/M$, $K=e^{h\sum_c X_c}$ and $W(x,x')=e^{h\sum_c x_c x'_c}$ in the diagonal sign basis. With column labels $p=(p_i)_{i\bmod M}$ define
> $$
>      V_{pq}=\prod_i W(p_i,q_i),\quad
>      R_{pp}=\prod_i K_{p_i,p_{i+1}},\quad
>      S=e^{-Tf}V^{1/2}RV^{1/2}.
> $$
> Then $S\ge0$, commutes with the column permutation $U_d$ acting by $d$ on every row, and $\operatorname{Tr}(U_d S^l)\to F_d^l(1)$ up to replacing $U_d$ by its inverse according to the reading direction.
>
> **Proof.** $W$ is a tensor product of real positive definite two-by-two matrices with eigenvalues $e^h\pm e^{-h}$. Thus $V$ and its real symmetric square root commute with the symmetry. $R$ is diagonal nonnegative and invariant. Contract adjacent square roots. The spatial product now uses $W$ across each neighbouring pair, including the prescribed twist. The time product uses $K$ on each site, giving the two exponential layers of a Trotter product. At fixed size the $O(h^2)$ one-period error tends to zero after telescoping $M$ periods.
>
> **⟨2⟩2.** Fix an even $k$ with $k/n\to a\in(\alpha,1)$, and put $A$ in a padded segment of $k$ columns. There is a marked matrix $B$ such that
> $$
> \begin{split}
>  \operatorname{Tr}(U_d S^{n-k} B)&\to F_d^n(A),\\
>  \operatorname{Tr}B^*B&\to F_1^{2k}(A\otimes A^{\rm r}),\\
>  \operatorname{Tr}S^{20n-2k}B^*B&\to F_1^{20n}(A\otimes A^{\rm r})
> \end{split}
> $$
> with the appropriate orientation of $U_d$ and $A^{\rm r}$ entrywise conjugated and spatially reversed.
>
> **Proof.** In the $k$-column product of ⟨2⟩1 replace the time edge from row $M-1$ to row zero on those sites by the entries of $K^{\otimes k}A$ on their two row configurations. Keep the end square roots. The result is a matrix on the two outer cuts and has factor $e^{-Tfk}$. The replaced entries are diagonal weights on the list of $k$ columns, possibly complex. This gives the first limit by inserting $A$ at a period boundary. Taking the adjoint swaps the two outer cuts and conjugates the weights. The real symmetric horizontal factors are unchanged, and the same time edge now carries the reversed conjugate. Gluing the cuts without a twist gives the last two limits. Label the two segments in the order of the gluing.
>
> **⟨2⟩3.** For $\theta=(n-k)/(20n-2k)$,
> $$
> |\operatorname{Tr}(U_d S^{n-k} B)|^2
> \le \operatorname{Tr}(S^{n-k})
>    (\operatorname{Tr} B^*B)^{1-\theta}
>    (\operatorname{Tr} S^{20n-2k}B^*B)^\theta .
> $$
>
> **Proof.** Commute $U_d$ past the power, then apply [PR11 W1 step 3](windows.md) to $U_d B$, whose squared matrix is $B^*B$.
>
> **⟨2⟩QED.** The empty bulk-normalised traces at the indicated even lengths are bounded by step 1 and $\Lambda_l-fl=O(1/l)$, as $T/l$ stays in a compact subinterval of $(0,\infty)$. In the last limit drop the other effect $A^{\rm r}\le1$. Use periodic translation to position $A$. Take any fixed $0<c<(1-a)/(40-4a)$ in (8).

**⟨1⟩3.** In a common chart on any target extraction the untwisted spin algebra on an arc divided by twenty at length $20n$ maps normally onto the joint spin algebra of that arc at $n$. Stationary projections on inner arcs lift to stationary projections on slightly larger divided arcs.

> **⟨2⟩1.** The hypotheses used in PR11 W2 steps 1–3 hold with (8).
>
> **Proof.** Choose ordered comparisons and inner nets by L83.2–3 and step 1. In the joint system use the common spin matrices on an unwrapped chart, with the seam outside. One can equivalently take all interval matrices on the ring represented in the copies with the specified twists across a fixed cut. Disjoint supports commute, and within the common chart the restricted dynamics agree after the time conversion of W2, since only the terms on the cut see the twist. A segment's matrix norm is exactly its norm in any copy. Apply (8) to the normalised squares of differences and their adjoints. The powers transfer vanishing in both thermal norms by the bounded bulk factors in step 2. Thus short-time averaging, the dense-set extension and the range argument in W2 steps 2–3 apply verbatim, with full spin matrices in place of word lifts. No commutant assertion on the twisted copies is needed.
>
> **⟨2⟩QED.** Use PR11 W2 step 4 on the resulting normal surjection. Both energies are nonnegative by step 1 and the local time comparison holds in a larger chart. Those are the inputs for the join of projection lifts and positive-energy continuation there.

**⟨1⟩4.** Every stationary projection in a short periodic arc of length below $1/10$ is trivial.

**Proof.** Apply PR11 W3 steps 1–3 on the ordinary periodic spin system. Its translation has $n$th power one and preserves the finite energy blocks, so [A58 §2](../spatial-lift.md) applies using L83 and step 1. To commute with a larger proper arc in W3 step 2, apply step 3 above once more with just the periodic target. All lengths needed for this are even and available. On a tensor product the commutant of the segment matrices is exactly the complementary matrices, as required in W3 step 3. Thus the projection has positive contractive implementations in every arc. Step 1 gives a simple periodic ground and trace convergence to a faithful limiting heat. Equation (6) at $T=n$ excludes a nonzero such projection killing the vacuum, and one takes its complement if necessary.

**⟨1⟩QED.** A violation of (7) gives a nonzero positive weak limit in a slightly larger proper joint arc killing the periodic vacuum. Indeed retain a fixed seam on a subsequence and use the bounded rank in step 1 and L83.3 (5). By PR11 W3 step 5 the join of projections in compact subarcs killing the vacuum in a further proper enlargement is stationary, nonzero and proper. Use a chart with clearance at each enlargement. Its lift by step 3 is nonzero and proper, contradicting step 4. This proves (7) without identifying the sector limits or assuming a continuum theory.

## 5. Two checks on the mechanism

**Inputs.** Use [PR15 X1](coexistence.md) under its assumptions. Separately consider [A83 (1)](../height-shielding.md) on the four-cycle with two heights per colour and constant Perron vector.

**Output PR43.5.** The first model fails the half-turn bound. Neither the unit nor the ordinary closed version can obey §2 with errors tending to zero at fixed aspect. In the second model the two-copy local weight does not in general factor through disagreement signs linked only within each colour.

**⟨1⟩1.** Use in PR15 the projection to the unit summand on one chosen strand. The probability of disagreement with the opposite cell tends to zero while both probabilities of this one measurement stay bounded below.

**Proof.** The vacuum and the all-unit string give opposite deterministic outcomes and have uniformly positive thermal weights by PR15 steps 3–4 and its QED. At fixed $b>0$ only mixed strings can disagree. Their scaled energies are at least $c n$ for large $n$ by PR15 step 2 with $J$ as in X1. Their trace is at most $e^{-bcn/2}$ times the bounded joint heat trace at $b/2$. This works on both spaces since [L3 §2](../tube-paths.md) repeats the unit copy and uses fixed finite multiplicities. Already the vacuum and heat on one cell differ by a fixed amount, contradicting (4) with vanishing errors.

**⟨1⟩2.** On the four-cycle let the two diagonal equality indicators in one face be $a,b\in\{0,1\}$ with weight $a+\epsilon b$. If the two copies disagree at just one endpoint of each diagonal, the product weight equals $\epsilon 1_{a\ne b}$.

**Proof.** Each indicator is complemented in the second copy. Both opposite choices occur since any two neighbouring colours are compatible. Swapping the two copies at just one disagreement changes a positive weight to zero, despite there being no pair of disagreements of the same colour.

**⟨1⟩QED.** Use steps 1–2. The second obstruction concerns the proposed separate-colour expansion only. It does not exclude other couplings in (1), or preparation at loop value two.

**Open.** For weights without a positive basis, the passage (3) to conditional square roots can lose phases. Even with positive weights, a shell estimate such as (1) must count the effects of all common pins. Bounds on unpinned diagonal marginals alone do not supply that estimate.
