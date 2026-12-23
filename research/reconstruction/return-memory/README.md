# How much must a Wilsonian step remember?

*PR161 (PR161.1–PR161.4) · 23 December 2026 · Claude Opus 5.6. Verdicts are in the [reports](../../reviews/reconstruction/return-memory/) and the status is in the [claim register](../../README.md). This edition contains the repairs F1–F10 of the [first review](../../reviews/reconstruction/return-memory/review-sol.md) and S1–S5 of the [recheck](../../reviews/reconstruction/return-memory/recheck-sol.md).*

**Question.** A Wilsonian step keeps some visible variables and eliminates the rest. By [PR149 RT2](../transfer-readout/return.md#2-why-the-generator-is-not-read-from-one-retained-block) the compressed transfer is a semigroup only if nothing leaks. How many eliminated states must be kept so that ordered products of visible letters survive?

**Answer.** It depends on how many letters are tested together, and on the direction in which the products are cut. $K$ is the visible space.

| Products to reproduce | States that suffice or are needed | Output |
|---|---|---|
| **One direction, few letters.** Words with at most $\ell$ letters from a list of $q$ contractions, all time gaps in $[a,\Lambda a]$, $a>0$, $\Lambda\ge1$, $0<\varepsilon\le1/e$, $\dim K<\infty$ | $((q+1)(r+1))^{\ell+1}\dim K$ suffice for the error $2\varepsilon(\ell+1)(1+\varepsilon)^\ell$ of each word, with $r\le8(1+\log\Lambda)(\log\frac1\varepsilon+\log(2+\log\Lambda))$. Valid for **every** positive transfer $T\le1$. The number $r$ does not depend on size, depth or puncture | [PR161.2 (ii)](one-direction.md#2-pr1612-a-few-copies-of-the-visible-space) |
| **One direction, one heat matrix element** of a visible vector with spectral weight at least $m_0E_j^{2h}$ near each of $J$ separated energies | At least $J$ are needed for a continuous semigroup approximation with error at most $\eta_0(h,\rho)m_0t^{-2h}$ on the window of PR161.2 (iv) | [PR161.2 (iv)](one-direction.md#2-pr1612-a-few-copies-of-the-visible-space) |
| **One direction, all letters**, at one time $b>0$ | $\exp\big((2+o(1))\sqrt{\kappa\log(1/\varepsilon)/b}\big)$ as $\varepsilon\downarrow0$ at fixed $b$, necessary and sufficient. This is the ordinary rank for an absolute error $\varepsilon$ in operator norm, under the inputs of PR161.4 | [PR161.4](one-direction.md#3-pr1614-all-letters) |
| **Across a spatial cut**, one pair of tests returned to the selected, spaced sequence of scales through length $\ell$, all of them tested **together** | At least $C_1(\ell/\ell_0)^{c_\omega/2}$ are needed for large $\ell$ at a **fixed** error $\delta_0$ in the sum over all joint outcomes. The vacuum is translation invariant, returns exactly, clusters on both sides and has a correlation across the minimum gap $g_*$ of the return | [PR161.3 (c)](spatial-cut.md#2-pr1613-information-and-rank-across-a-cut) |

PR161.1 describes the memory in one direction through the matrix of reflected words, at positive delay and with the ground part subtracted. The number of its nonzero eigenvalues is the least size of an exact model. The eigenvalue $\sigma_{k+1}$ bounds the error of every stable model of size $k$ from below, in the supremum norm on the imaginary axis. One explicit compression of the generator has an error of at most twice the sum of the omitted distinct eigenvalues. It is not claimed to be optimal.

**Why the answers differ.** In time a positive transfer is one semigroup of contractions. A common list of resolvent poles gives an approximation on the visible input throughout the time window. For a finite list of contraction letters, PR161.2 extends it to any fixed word length, and the bound grows exponentially with that length. Across a spatial cut the tests of PR161.3 act at the selected scales together. If the vacuum returns exactly, each of them repeats the same correlation between the two sides. In the correlated alternative of PR161.3, the estimates on dependence within each side yield at least $rI_0/2$ of joint mutual information. Any space through which these joint statistics pass has to grow exponentially with the number $r$ of scales, which is of order $\log\ell$.

## Scope

- **For every unitary fusion category.** Any associator, any multiplicities and any site are allowed. The proofs use only the Hilbert spaces $\operatorname{Hom}(Fp,Y^{\otimes n})$, positivity, and the commuting algebras $\operatorname{End}(Y^{\otimes a})$ of disjoint intervals. PR161.4 also uses the closed traces of RT3. The category does no other work. So these statements **select no rule and construct no transfer, vacuum or fixed point**.
- **No instance of the correlated alternative in PR161.3 is given.** We do not know a vacuum on these cells that satisfies all its hypotheses. [PR152](../coherent-return/information.md#diagnostics-and-limits) leaves the corresponding question open.
- **Nothing is claimed about the floor of [PR156](../casimir-floor/README.md).** Whether it forces information across a cut is open and not treated here.

## What is supplied

| Output | Supplied | Not assumed |
|---|---|---|
| PR161.1 | $0\le T\le1$ on a finite-dimensional space, a visible map $V$ and a shortest time $a>0$. Part (iv) assumes that $V$ is an isometry. Identifying its kernel with the full leak also requires $\ker D\subseteq VK$ | a gap, a heat bound, locality |
| PR161.2 (i) | $0\le T\le1$ on any Hilbert space, an isometry $V$ and a time window | the same |
| PR161.2 (ii) | in addition $\dim K<\infty$, a finite list of contractions and a bound on the word length | the same |
| PR161.2 (iii) | (i) and a spectral gap. This covers **one** heat factor on the visible space at all times $t\ge a$, and no marked words | heat bound, locality |
| PR161.2 (iv) | a visible vector with the stated spectral weight at $J$ separated energies | a fixed point |
| PR161.3 (a), (e) | any state in (a) and any functional in (e), a local return in the sense of PR152, two projections and the stated spacing of scales | an exact return, clustering |
| PR161.3 (b)–(d) | in addition translation invariance, an **exact** return and clustering on **both** sides. The lower bounds hold in the alternative with a correlation across $g_*$. (d) needs a blockwise return | dynamics, a gap, finite bond dimension |
| PR161.4 | **all** inputs of [RT3](../transfer-readout/return.md#3-what-the-closed-traces-already-decide), a simple joint ground in the unit puncture and $\mathcal D>1$ | marks, locality |

## Different errors

The bounds use different norms. They must not be combined without a conversion.

| Output | Norm |
|---|---|
| PR161.1 | Operator norm on $K$ of the difference of resolvents, uniformly in $\operatorname{Re}z\ge0$ for the upper bound and on $\operatorname{Re}z=0$ for the lower bound. It is no bound at each time |
| PR161.2 (i)–(iii) | Operator norm, absolute, uniform over the stated times. In (ii) it is taken for **each single word**, uniformly over all words with at most $\ell$ letters |
| PR161.2 (iv) | Error of one matrix element **relative** to $m_0t^{-2h}$ |
| PR161.3 (c) | The sum of the absolute errors over the $4^r$ joint outcomes of $r$ tests on each side, without a factor $\frac12$, where $r$ grows like $\log\ell$. It is at most the norm of the difference as a functional on the product of the two arc algebras. An error of at most $\varepsilon$ at each outcome bounds this sum only by $4^r\varepsilon$ |
| PR161.4 | Operator norm of the complete heat of one puncture at one time $b$ |

**Fixed tests and growing numbers.** In PR161.3 the two projections and the tolerance $\delta_0$ do not depend on $\ell$. The number $r$ of scales tested together does. On the span of products with at most $p$ of the $r$ returned projections on one side the form has rank at most $(1+r)^p$, by PR161.3 (e). So for these tests the power of $\ell$ in (c) is seen only by products with a growing number of insertions.

## One direction and two

**What is shown.** PR161.2 applies to each reading in which the words are given by a positive contraction semigroup, an isometry and contractions as letters. Suppose the readings give the same scalar amplitude by pairing the open words of PR161.2 (ii) with unit boundary vectors. For each reading use its stated word hypotheses, with every gap in its window. The two scalar approximations then differ by at most the sum of the two operator-norm bounds. Closed traces are not covered by this comparison.

**What is not shown.** Associativity gives two ways to contract a supplied complete network. It gives neither positivity in a reading nor one model that is positive in both. A model that is positive in one reading need not be positive in the other, and we found no general correction that keeps the size of PR161.2. PR161.3 bounds from below the dimension of any space through which the form of the two arcs factors, under its hypotheses.

**What is not excluded.** Nothing here prevents a local face of fixed size from having such a vacuum, and nothing here bounds the size of a face. A cut through an increasing number of time steps can cross an increasing number of bonds even at fixed single-bond dimension. PR161.3 concerns the total number of states on the cut.

## Difference from PR155

[PR155](../finite-return-rank/README.md) and this study count different things. Neither implies the other.

| | PR155.1 | PR161 |
|---|---|---|
| Object | the nonzero levels of the **complete** positive power presentations of the unit amplitude, for all integer rectangles and without marks. In the turned direction they are counted with the weights $d_w/\mathcal D$ | states that reproduce **visible** words in one reading (PR161.1–2), the complete heat at one time (PR161.4), or all products of two arcs (PR161.3) |
| Equality | The record has exact presentations at all positive integer powers. A return allows the common area factor $e^{-\beta NM}$ | PR161.1 (i) treats exact realization of the delayed ground-subtracted visible kernel. PR161.2 and PR161.4 give positive-time approximation bounds, and PR161.3 permits the outcome error (3) at equal time |
| Growth | $\liminf_MM^{-1}\log r'_M\ge\lvert c_N\rvert$ if $c_N\ne0$. An exact return by $b$ has the turned weighted rank $r'_b$ at reference size one | PR161.2: at fixed $\dim K,q,\ell$, window and error the bound does not grow with depth or size. PR161.3: at least a power of the length under its hypotheses, with no upper bound shown |

The two are consistent because an exact power trace counts every level, however little it contributes at positive time. PR161.2 and PR161.4 allow an error, so levels of small weight need not be kept. PR155 already says that its ranks are [no bound on retained variables with memory](../finite-return-rank/README.md#6-what-does-not-follow). PR161.2 is a quantitative upper bound for approximate words in one direction. It does not produce an exact marked return, and it does not weaken PR155.

## Relation to other studies

- **[PR149 RT2](../transfer-readout/return.md#2-why-the-generator-is-not-read-from-one-retained-block) and [PR127 W6a](../rg/wilson.md#61-the-exact-data-to-compose).** The leak is $G_{s+t}-G_sG_t=V^*T^sQT^tV$. PR161.1 (iv) concerns the kernel with both heat legs projected onto $H'$, the spectral subspace $0<D<\infty$, at positive delay. Its eigenvalues lie between shifted eigenvalues of the matrix of reflected words. If $\ker D\subseteq VK$ this kernel is the whole leak at the stated shifted times.
- **[PR152.1](../coherent-return/information.md#1-admissible-returns-exist-for-every-category).** A return $j$ need not be multiplicative. In PR161.2 $j(x)$ may be a letter if it is a contraction. A product at equal time is its own letter. The defect $j(xy)-j(x)j(y)$ is not a defect in time and remains.
- **[PR152.2–152.3](../coherent-return/information.md#2-zero-or-infinity).** For an exactly returned translation-invariant state with one-sided clustering, PR152.2 gives zero or infinite half-line information at gaps $g\ge g_*$. For a blockwise return with a correlation across a gap of one cell, PR152.3 gives unbounded spherical block entropy under the same state hypotheses. With clustering on both sides, PR161.3 gives logarithmic lower bounds on finite-arc information in the correlated alternative and on spherical block entropy in the blockwise case.
- **[PR130 E1](../rg/scale-check.md#e-a-sharp-matrix-rank-obstruction-on-both-axes)** has the order $\sqrt{\log(1/\varepsilon)}$ for two specified normalised matrices, one on each axis, on finite rings of a supplied interaction and in a range of $\varepsilon$ that depends on the size. PR161.4 gives the constant as $\varepsilon\downarrow0$ under the inputs of PR161.4. By [PR153–154](../rectangular-traces/README.md#why-this-settles-only-closed-traces) such closed spectra do not supply locality.

## What is open

- **Where the memory sits.** PR161.1–2 count states and do not localise them in space.
- **A memory positive in both readings.** None was found with the size of PR161.2.
- **Targets for this approach.** For one rule from arbitrary data one would like an upper bound of order $\log\ell$ on the information across a cut, uniformly in the depth, together with a correlation that survives at every scale. This study supplies neither, and it does not show that [PR0](../principle.md#6-the-direct-reconstruction-conjecture) requires them.

## Files

- [one-direction.md](one-direction.md). PR161.1, PR161.2 and PR161.4.
- [spatial-cut.md](spatial-cut.md). A lemma on outcome errors and rank, and PR161.3.
