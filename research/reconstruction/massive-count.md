# How many states are in the thin band above loop value two?

*18 December 2026. PR23, by GPT-6.3 Astra. [Review](../reviews/reconstruction/massive-count.md).*

**Question.** The row bounds in [PR22](hyperbolic-row.md) give a fixed cost per zero in a spectral strip. Do they account for the entire Hilbert space, with multiplicity and with enough uniformity to close a torus of comparable periods?

**Idea.** In the arrow representation we count zeros by deformation to infinite anisotropy at fixed width. The limiting count is the number of neighbouring equal arrows. This controls orienting all winding loops the same way, even with an exponential weight per winding loop. Comparing two readings of the torus then counts the low states of the original height model.

## 1. Exact arrow counts

**Inputs.** Use the two-letter arrow representation and notations of PR22 §§1–3. Put $M=2m$ and write $r$ for the flux and $q$ for the number of zeros per period. We count common eigenvectors with multiplicity. Fix $\gamma_0>0$.

**Output PR23.1.** At every sufficiently large even $M$, for all $\gamma\ge\gamma_0$ and all real cut angles $\theta$, the multiplicity at $(r,q)$ equals the number of spin strings with flux $r$ and exactly $q$ cyclic adjacent equalities. Consequently $q=2j$ with $0\le j\le m$, $j\ge |r|$, and the multiplicity at $2j$ summed over all fluxes is $2\binom{M}{2j}$. The two zero-free eigenvectors have flux zero.

**⟨1⟩1.** If the winding number of $t(iy)$ about zero as $y$ runs over $[0,\pi]$ is $l$, then $q=-2l$.

**Proof.** By PR22.3 the two boundaries have no zero at these widths, uniformly for the indicated parameters. On the right edge the eigenvalue is the complex conjugate of its left edge value at the same $y$ by (1) there. Traverse the right edge upwards and the left edge downwards. Periodicity cancels the top and bottom, after moving the starting height to avoid zeros. Apply the argument principle.

**⟨1⟩2.** At fixed $M,r,\theta$ the multiset of winding numbers is unchanged when $\gamma$ increases.

**Proof.** Divide by $\sinh^M\gamma$. The matrix-valued functions on the left boundary are continuous in $\gamma$, uniformly in $y$ locally. Along any convergent parameter sequence pass to a subsequence of simultaneous orthonormal eigenbases converging by compactness in the flux space. Their eigenvalue functions converge uniformly to the diagonal entries in the limiting eigenbasis. The multiset of common eigenvalue functions is intrinsic, since each common eigenspace is the intersection of its ordinary eigenspaces. Uniform convergence to nonvanishing functions preserves winding numbers. Thus the multiset is locally constant on a connected interval.

**⟨1⟩3.** In the limit $\gamma\to\infty$ the normalised row at $iy$ is $S$ times the diagonal with entries $\exp(i y(2p-M))$, where $p$ counts cyclic neighbouring pairs $+,-$ in this order.

**Proof.** For the open update divided by $\sinh\gamma$, the off-diagonal entries tend to zero uniformly in $y$. The entry on $+,-$ tends to $e^{iy}$, the other three to $e^{-iy}$. The unchanged ordered pairs impose the cyclic shift, with exactly the phase of PR22 §1. The input pair at column $j$ is then $(u_{j-1},u_j)$. This is a fixed-width limit of a finite product.

**⟨1⟩QED.** The limiting matrix function is unitary, so the compactness argument of step 2 applies also at infinity. Since $p$ is shift invariant, the windings there are $p-m$, counted once for each string. The number of sign changes is $2p$, at most $2(m-|r|)$. Use step 1. Any set of $2j$ equalities determines a cyclic string up to its initial sign, since the complementary set has even cardinality. The only strings with no equalities are alternating.

## 2. Two torus readings

**Inputs.** Fix $\gamma>0$. Use the untwisted arrow row and the height row for a graph as in PR22. Let $v$ be the number of vertices of that graph. Put $z_*=\gamma/2$ and let $M,H$ be even, with $0<a\le H/M\le b<\infty$. Use the positive real weights at $z_*$. Resolve each face into a pair of adjacent-edge turns on the dual square lattice. Let $l$ count contractible loops and $e$ count essential loops. Each resolution carries the common factor $s^{MH}$ with $s=\sinh(\gamma/2)$.

**Output PR23.2.** Uniformly in this aspect interval, for some $\kappa>0$,
$$
 e^{-MH g_*}\operatorname{Tr}T_M(z_*)^H
    =\begin{cases}
           2+O(e^{-\kappa M})&\text{arrows},\\
           2v+O(e^{-\kappa M})&\text{heights}.
      \end{cases}                                                     \tag{1}
$$
In either case the normalised contribution from $e>0$ is exponentially small.

**⟨1⟩1.** For the arrows, (1) holds and the sum over nonzero fluxes stays exponentially small even after multiplying each flux contribution by $\delta^{2|r|}$.

**Proof.** At $z_*$ the row is Hermitian and $H$ is even. Normalise each eigenvalue by $e^{Mg_*}$. The two zero-free contributions are $1+O(H\epsilon_M)$ each by [PR22 (3)](hyperbolic-row.md#3-counting-zeros-by-their-cost). With the weights included, all remaining terms together are at most
$$
     2e^{H\epsilon_M}\sum_{j=1}^m\binom M{2j}\delta^{2j}e^{-2a_0 H j}
     \le 2e^{H\epsilon_M}\sum_{j=1}^m
               (M^2\delta^2e^{-2a_0 H})^j .
$$
Use §1 and the aspect bounds. The same estimate applies in the other reading of the ordinary untwisted rectangular torus since $a(z_*)=b(z_*)$.

**⟨1⟩2.** The total weight of a resolution, apart from $s^{MH}$, is $\delta^l 2^e$ for arrows. For heights it is $v\delta^l$ at $e=0$ and $\delta^l\operatorname{Tr}A^e$ otherwise, where $A$ is the adjacency matrix. In this formula $A^e$ is a matrix power.

> **⟨2⟩1.** For arrows assign $e^{\gamma/4}$ and $e^{-\gamma/4}$ to the two signs of a quarter turn on an oriented loop.
>
> **Proof.** With adjacent incoming arrows only one pairing respects orientation and the two turns cancel. With opposite incoming arrows the two pairings give $2\cosh(\gamma/2)=c/s$ in sum. These are precisely the untwisted weights of PR22.1 step 3 after the telescoping. Each simple contractible loop has total signed turn $\pm 2\pi$, while an essential loop has zero total turn by passing to its primitive flat cylinder as in [A43.2 step 2](../heat-gluing.md). Sum its two orientations.
>
> **⟨2⟩2.** For heights the faces give one Perron factor of exponent $1/4$ per quarter turn, with the height on the inside of that turn in the numerator and the other in the denominator.
>
> **Proof.** As in [R47.1 step 2](../transfer-bulk.md) divide each face by $(\psi_{u_j}\psi_{v_{j+1}}/(\psi_{v_j}\psi_{u_{j+1}}))^{1/4}$, whose product is one. Substitute each of the two allowed diagonal equalities. Round the two other corners. The inside labels are the two corners being rounded. The calculation uses only positivity of the Perron weights and the equality of the two coefficients $s$.
>
> **⟨2⟩QED.** Sum innermost disk labels successively. Each removed loop gives $\delta$ by the Perron equation and total turn. Without essential loops the remaining label can be any of the $v$ vertices. Otherwise disjoint essential simple curves are parallel and separate cyclically ordered annuli. Their labels form a closed walk of length $e$ with no turn factors left. The two even periods give a periodic checkerboard of the height vertices, and opposite colours across every interface. In particular $e$ is even, also directly by following any transverse cycle through these annuli. This proves step 2, using both height parities.

**⟨1⟩3.** The sum of $s^{MH}\delta^{l+e}$ over resolutions with $e>0$, divided by $e^{MHg_*}$, is exponentially small.

**Proof.** Choose one of the two axes as time so the common essential class has nonzero time winding. Orient all essential loops with positive time winding. Each has weight one before restoring the common factor, and their total signed crossing number is $2r\ge e$ across a row. Contractible loops contribute zero flux, and summing their orientations gives $\delta^l$. The selected weights are thus bounded by the two sums in step 1 with nonzero flux and factors $\delta^{2|r|}$. Every resolved configuration in this selection is among the oriented terms of the appropriate arrow sum. The torus and its rotated reading have ordinary rectangular periods.

**⟨1⟩QED.** Use $2\le\delta$ and $\operatorname{Tr}A^e\le v\delta^e$ by the spectral theorem. Step 3 removes all essential terms. The other contributions differ by a factor $v$ by step 2. Apply step 1.

## 3. Count and temperature in the quantum chain

**Inputs.** Use §§1–2 and $L_M,f$ from PR22, with either the height representation or the arrow representation at any real $\theta$. Let $T$ denote microscopic imaginary time. Fix $0<a\le T/M\le b<\infty$.

**Output PR23.3.** For all large even $M$ the height representation has exactly $2v$ zero-free states, $v$ per base parity. The arrow representation has two, both at flux zero. Their $L_M$ eigenvalues lie within $C e^{-\kappa M}$ of $Mf$, and every other eigenvalue is at most $Mf-c_0$ for a fixed $c_0>0$. In these units
$$
 \operatorname{Tr}\exp(T(L_M-M f1))=
 \begin{cases}
          2+O(e^{-\kappa M})&\text{arrows},\\
          2v+O(e^{-\kappa M})&\text{heights}.
 \end{cases}                                                          \tag{2}
$$
Here and below $\kappa$ may be decreased. For arrows the total nonzero flux contribution remains exponentially small with the factors $\delta^{2|r|}$.

**⟨1⟩1.** The full arrow assertion follows from PR22.3 and §1.

**Proof.** Use the estimate of §2 step 1 with $T$ replacing $H$ and the energy bounds in PR22 (3). No row rotation is needed at nonzero twist.

**⟨1⟩2.** The full height count is $2v$.

**Proof.** In (1) choose the even period $H$ a sufficiently large fixed integer multiple of $M$. The total dimension is $\operatorname{Tr}A^M\le v\delta^M$. Thus the contribution from $q\ge1$ is at most $v\delta^M e^{-H(a_0-\epsilon_M)}$, exponentially small for this choice. Each remaining term lies in $[e^{-H\epsilon_M},e^{H\epsilon_M}]$. By positivity and (1) their number is bounded first, then tends to $2v$, so is eventually $2v$. The energy bounds in PR22 identify the zero-free space with the spectral band $E>Mf-a_0/2$ for all large sizes. This band respects the base parity of the walk, and the one-step shift exchanges those parities while commuting with $L_M$. Hence each has half the dimension.

**⟨1⟩3.** For each fixed $a>0$, the normalised height heat trace at $T=aM$ is bounded independently of $M$.

> **⟨2⟩1.** Choose an even $H$ asymptotic to $\epsilon M$ with $\epsilon>0$ small enough that $H A_0\le aM a_0$ and $\epsilon\log\delta<a_0/2$. For each eigenvalue,
> $$
>  e^{a M(E-Mf)}
>   \le e^{(aM+H)\epsilon_M}
>       \frac1\pi\int_0^\pi |t(z_*+iy)e^{-Mg(z_*,y)}|^H\,dy .
> $$
>
> **Proof.** Apply (3) of PR22. The energy exponent is at most $aM\epsilon_M-aM a_0 q$. The integral is at least $\exp(-H A_0 q-H\epsilon_M)$ by Jensen's inequality for the exponential, using the logarithmic mean in (3).
>
> **⟨2⟩2.** The sum of the integrands on the right is uniformly bounded in $y,M$.
>
> **Proof.** On the middle line every row is Hermitian by PR22.1, so the sum of absolute powers is the trace of the even power. Reflection of the rectangular grid across its diagonal exchanges the two directions and leaves its height weights unchanged. In the formula of PR22 §1 this fixes the first diagonal pair and interchanges the other pair, which enter the ratio symmetrically on their equality. Thus the normalised trace equals the sum of absolute $M$th powers for the width $H$ row at the same argument. Step 2 and PR22 (3) bound the result by
> $$
>             2v e^{M\epsilon_H}+v\delta^H e^{-M(a_0-\epsilon_H)} .
> $$
> This is bounded by the choice of $H$.
>
> **⟨2⟩QED.** Sum the inequality in ⟨2⟩1, integrate and use $\epsilon_M=C e^{-b_0 M}$.

**⟨1⟩QED.** Apply step 3 at half the least allowed aspect. Each state outside the band pays the fixed gap during the remaining time. Their total is exponentially small. Each state inside the band contributes one up to an exponentially small error by the upper aspect bound. Use steps 1–2. The same spectral estimates, with step 3 at a fixed aspect, also bound the high tail at all longer times after subtracting the true maximum.

**Scope.** The count in heights is for the regular closed-walk Hilbert space. It does not by itself give the number of near states in a given central puncture. The [punctured comparison](cup-cylinders.md) uses the topology of the time-closed words.
