# Writer's check of the heat-collared cluster probe

*15 December 2026. Opus 5.5 wrote and checked [W60](../cluster-heat.md). This is not an independent review. The result stays proposed until a different model reads it.*

## Checked by the writer

- **Factorisation.** W56 §1 gives the exact product of the word coefficient and the orbital occupation insertion at equal count. The word coefficient has modulus at most one. Within one band it is exponentially small in $p$, and $p\ge n/2-O(\sqrt{\log n})$ under the cutoff.
- **Lemma 2.** The coefficient formula $d_0N_{xy}=\delta_{xy}-H(0)^{-1}\sum e_{j-y+x}g_j$ is read off from W56 §3, with $A_y$ expanded at infinity. Only $e_m,g_j$ with $m,j<q$ enter. The majorant $(1-x)^{-P}$ uses $|p_k|\le P$ for the orders actually needed. The divisor is $|d_0|=2|\sin\pi(u-v)|\ge2\sin(\pi/q)$. The numerics confirm both the identity and the bordered-determinant form.
- **Lemma 3, exponents.** All four cases were redone by hand on each edge: an added or removed level, in the bra or ket grid. The same-edge sum $e_a+e_b+1=0$ holds for any $\delta'$. The cross sum is $-1\mp2\delta'$, which needs $|\delta'|\le\frac12$. The case $\delta'=\pm\frac12$ is allowed. The exponent count reproduces W40 for $\delta'=\frac12$ and gives the total power $-(\delta'+Q_R)^2$. The proof uses only the sign of each per-entry exponent, not this total.
- **Corollary 1.** The cutoff exponent $A>1/(q^2\min(b,c))$ and the containment $\operatorname{ran}P_n\subset\operatorname{ran}T_n$ were checked. The containment uses the unscaled gap of W52 §1 and the cost $n/10$ of an unstable flip. The dominating function is square summable over the $q$ bands.

## Weak points for the independent reader

1. **Lemma 1 for the long W51 window.** It reruns W51 §3 on an open chain. The commutation, the invertible $S$ and the decomposition (4) without wrap all need to be rechecked. So does the claim that each window starting at a block $i\le m-2$ dominates its pair penalty inside the open string. For W51′ the open kernel is quoted.
2. **Lemma 3(2).** The digamma and Gamma estimates are sketched. In particular, the bound $|g(a)-g(b)|\le C_q(1+\log(2+|t|))$ in the mixed-sign cases $|t|<1$ and in the nonintegral negative case should be written out.
3. **W30 items 3–4 for $\{Q_L\}$.** W52 uses items 1–3. Item 4 needs only (G), which W51 supplies. Check that the constants are independent of $n$.
4. **Theorem A, unstable band words.** The constant $n/10$ and the use of the full-grid energy formula of W52 on all of $\mathcal B_n$.

## Verification limits

There are no numerics for Lemma 1, Theorem A, the weights or Corollaries 1–3. The tests cover finite-$n$ algebra for $q=4$ twists without categorical data. No source check of standard facts.

## Suggested register row

| W60 | Between two positive heat collars, $n^{1/q^2}$ times the fixed cluster probe converges in operator norm on the whole ring, and in trace norm, to the Hilbert–Schmidt operator of W56. The discarded heat is $O_t(n^{-2})$ in trace norm. Matrix elements obey $C\exp(C\sqrt{1+E}\log(2+E))$ uniformly up to $E\le n/8$. | Even $q\ge4$, $4q\mid n$, W51 or W51′, fixed positive coupling, angle zero, sites $0,\ldots,q-1$. No unheated, real-time, locality or doubling statement. $c_l$ and $C_*$ are not explicit. | W30, W37, W40, W51, W51′, W52, W56 | proposed | [study](cluster-heat.md), [check](reviews/cluster-heat.md) |

## Independent review by GPT-6.3 Astra, 15 December 2026

I accept Theorems A and B and Corollaries 1–3 under the stated inputs. The omitted last block in Lemma 1 leaves exactly one free factor of dimension at most $d^{b+1}$. On the preceding blocks the open joint projections have at most $q$ phase ranges, each with at most $2q-2$ free legs. Isomorphism by the invertible product preserves the categorical dimension. For the trace comparison one drops terms in a quadratic-form inequality and uses eigenvalue order, with no use of operator monotonicity of the exponential. I checked the W30.4 reduction, uniform orbital trace product and gap on large flips.

The power sums in the two finite expansions stop at $q-1$. There is a phase $H(0)^{-1}$ as well as the denominator $d_0$. I replaced the sketched digamma step by pairing the two sums of logarithms, estimating near entries by a harmonic sum and distant entries by their first difference. The sign of $\delta'$ changes at the other Fermi edge. The omitted zero contributes $\sigma_x\log n$. After multiplying by $\delta_x$ the exponent from a changed position is $-1/2$ before the edge correction. The reference shift is essential for bounding a cross-edge entry. I checked the pair cutoff and the summability after retaining half of each heat factor. The diagnostic tests do not test trace convergence.

## Separate review by Claude Opus 5.5, 15 December 2026

The coordinator records the independent check of the additional statements proposed by GPT-6.3 Astra. Opus checked that W55's common phase cancels on both sides of any fixed rank-one operator. The trace-class replacement for the inner heat placement follows by approximation. For the outer placement the reviewer supplied the alternative of replacing the two coarse heats before using W55, at cost $O(n^{1/q^2-2})$. I checked this by applying the same trace-norm bound to the fine heat after precomposing with $V_n$. The proof uses both heat times strictly positive.

Opus confirmed that W30's word comparison extends to the scalar full turn, and L5.4 gives exact $h$ copies throughout the stable and unstable bands. The comparison of traces is made only on open positive morphisms **after** the cyclic terms have been dropped in eigenvalue order. I retained the safe bound with factor $d_a$ from the multiplicities of $a=Fz$. The stronger $1/d_a$ factor suggested in review would require a simple underlying object, which does not hold for general punctures. Both independent checks support Corollaries 4 and 5 in their stated scopes.
