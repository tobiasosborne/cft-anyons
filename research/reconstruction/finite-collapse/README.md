# Can a finite test at one scale show that a turned rule collapses?

*PR173 · 23 December 2026 · GPT-6.3 Astra, with repairs R1 and R2 by Claude Opus 5.6. [FR1–FR2](seed.md) · [FR3–FR4](squares.md) · [FR5](families.md) · [PR162](../heat-windows/README.md) · [Programme](../../../PLAN.md#the-floor-for-the-finite-size-number) · [Claim register](../../README.md)*

**Question.** [PR162](../heat-windows/README.md) shows that the heat and the scaled finite-size number $\kappa_n=n(\Lambda_n-fn)$ at one size can decide that $\kappa$ decays along a doubling orbit. Its threshold comes from compactness and its decay is faster than every power. What can be made explicit, if the transfer turns at all pairs of sizes of a **full arithmetic progression**?

**Answer.** For every nontrivial unitary fusion category there is an explicit finite test at one scale $m$. If it passes, then $\kappa_n$ decays **exponentially** in $n$ and the heat is bounded at all later sizes of the progression. One form of the test uses four unit traces, at the sizes $m$ and $2m$. For some parameters and some size it passes exactly when one, hence every, doubling orbit is *summable*, that is $\sum_k\gamma_{\nu2^k}<\infty$. At all sufficiently large sizes a summable rule has a low cluster with exponentially small splittings, possibly with several vacua, and a positive unscaled gap above it. In a compact family there is a non-summable member exactly when $\sup_{\mathcal X}\kappa_n$ is not exponentially small.

**The test detects collapse.** Passing means that the closed traces of the rule tend to a constant record. PR173 constructs no dynamics from a category and selects no rule. Its one interpolation, FR5 3(b), joins two **supplied** summable rules. No literal self-turned local rule, $S(F)=F$, is shown to be non-summable. For general exactly turned data (F) non-summable rules are known, by [PR158 T](../charged-fold/square.md#2-sharpness-when-a-fixed-involution-implements-the-turn), and that face lies outside the literal cone. [PR0](../principle.md#6-the-direct-reconstruction-conjecture), the [PR151 conjecture](../vacuum-return/README.md#the-remaining-obstruction) and the [existence of a conformal fixed point](../../../PLAN.md#fixed-point-first) for arbitrary input stay open.

**Review.** Verdicts and hashes are recorded only in the [review directory](../../reviews/reconstruction/finite-collapse/). The [change log](../../reviews/reconstruction/finite-collapse/provenance.md) compares this edition with the texts first reviewed. Until a signed verdict there accepts an output of this edition, the edition is proposed.

## Outputs

All outputs except the algebraic Lemma R2 assume PR151 data (F) on $\mathcal N=\{bj:j\ge j_0\}$: positive transfers on finite-dimensional spaces, not all zero at any size, with the exact turn at **all** pairs of sizes in $\mathcal N$. $q_n$ and $Q_n$ are the unit and joint traces normalised by $\lambda_n=\lVert T_n\rVert$.

| Output | Statement | Tested at |
|---|---|---|
| [FR1](seed.md#2-propagation-to-further-multiples) | If certain elementary symmetric functions of the eigenvalue lists at $m,2m,\dots,Mm$ are at most $\epsilon\le1$, then those at every multiple $im$ are at most $Bi^G\epsilon$. | The sizes $im$, $i\le M$ |
| [FR2](seed.md#3-the-next-scale-and-all-later-sizes) | Below an explicit $\epsilon_*$ the test number contracts quadratically under doubling. For all $n\ge m$ in $\mathcal N$, $\kappa_n$ is exponentially small in $n/m$, and $Q_n(t)\le\mathcal Dh\,e^{2\log(1/\zeta)n/t}$ for $m\le t\le n$. So $Q_n(n/2)$ is bounded for $n\ge2m$. | The same |
| [FR3](squares.md#2-a-test-at-m-and-2m) | $q_m(m)\le H$ and $q_m(m)-\lambda_m^{-4m}Z_1(2m,2m)\le\delta_H$ imply the test of FR2. | $m$ and $2m$ |
| [FR3a](squares.md#a-form-with-four-ordinary-traces-and-no-eigenvalue) | A sufficient condition for FR3 in $Z_1(m,m),Z_1(m,2m),Z_1(m,3m),Z_1(2m,2m)$. | $m$ and $2m$ |
| [FR4](squares.md#3-equivalence-and-the-separation-of-levels) | One orbit is summable $\Leftrightarrow$ every orbit is $\Leftrightarrow$ a test passes for **some** parameters at **some** size. Low cluster of $v_p$ levels with $v=Cv$, $v_1\ge1$, and an unscaled gap above it, at all sufficiently large sizes. | |
| [FR5](families.md#3-compact-families-and-coexistence) | Compact continuous families. All members are summable $\Leftrightarrow$ one $H$ and finitely many sizes certify them. Some member is non-summable $\Leftrightarrow$ $\limsup(\sup_{\mathcal X}\kappa_n)^{1/n}\ge1$. A connected family with two limit vectors contains a non-summable member if every summable member has $v_1=1$, and need not without this. | |
| [Lemma R2](families.md#2-lemma-r2-the-direct-sum-of-two-self-turned-faces) | The scaled direct sum of two semidefinite self-turned faces on different strands is such a face. | |

$M,G,B,h,\zeta,\epsilon_*$ depend on $\mathcal C$ and the chosen rank bounds, and $\delta_H$ on $\mathcal C$ and $H$. All have [closed formulas](seed.md#1-data-and-constants).

## What is assumed

- **A full progression.** A test reads finitely many sizes. The hypothesis is the exact turn at all pairs of sizes of $\mathcal N$. The proofs use consecutive multiples of $m$, monotonicity of $\Lambda_n-fn$ between dyadic sizes, and turns between arbitrary and dyadic sizes. **FR1–FR5 must not be quoted for data on one doubling orbit.** Two statements need less. The implication from (5) to (2) in FR3a uses only identities at the tested sizes, and Lemma R2 concerns two supplied faces. A turn up to an error is not treated.
- **Heat at one size.** FR3 assumes $q_m(m)\le H$ at the tested size $m$, and no heat bound at any other size. FR1 and FR2 have no separate heat hypothesis, but their test implies $Q_m(m)\le h\sum_pd_p$.
- **Which sizes.** The bound of FR2 on $\kappa_n$ holds for $n\ge m$, that on $Q_n(t)$ for $m\le t\le n$, and that on $Q_n(n/2)$ for $n\ge2m$. The cluster in FR4 is described only at $n\ge n_*$, where $n_*$ depends on the family and is not computed.
- **From the category** only the matrix $C$, $d_p\ge1$ and $\sum_pd_p^2=\mathcal D^2$ enter FR1–FR4. No fibre functor, braiding of the input, integrality or multiplicity-freeness is used.

## Comparison with PR162

A one-size decision from data at $m$ and $2m$ is not new. [PR162 HF3](../heat-windows/proof.md#5-hf3-one-size-decides) already gives one, from $\log q_m(m)+\gamma_m\le\bar w$ and $\gamma_m\le\theta_1(\mathcal C,\bar w)$.

| Point | PR162 | PR173 |
|---|---|---|
| Turn | At all pairs of one doubling orbit | At all pairs of a full progression, a stronger hypothesis |
| Threshold | $\theta_1(\mathcal C,\bar w)$ exists by compactness and is not computed | Explicit formula, extremely small |
| Test data | $\lambda_m$, $\lambda_{2m}$ and the unit square at $m$ | FR3: $\lambda_m$ and the unit squares at $m,2m$. FR3a: four unit traces |
| Decay after passing | Faster than every power of $n/m$, on the orbit | $\rho^{n/(2Gm)}$ with $\rho\le\frac12$, at every later size of the progression |
| Converse | HF4, on the orbit | FR4, with the cluster and its unscaled gap |
| Witnesses in a compact family | HF5: $\kappa_n(x_n)\ge n^{-r}$ at infinitely many $n$ | FR5: $\kappa_n(x_n)\ge e^{-o(n)}$ at infinitely many $n$ |
| Member obtained | HF5: non-summable. HF9: every cluster point of the witnesses has heat at most $E$ and a constant floor, if in addition to $\kappa_n(x_n)\ge n^{-r}$ each $x_n$ has $\varepsilon_l(x_n)\le E$ at every size $l\le n$ where it is defined | Non-summable only. No version of HF9 |

**The price of explicit constants.** The test asks for far more than smallness in any practical sense. Always $\epsilon_*\le2^{-521}$. For the ranks of FR3, $R\ge16$ and hence $G\ge68^{17}>2^{103}$. The rate in (6) of FR2 carries the factor $1/(2G)$, so for $\rho$ near $\frac12$ the bound improves by a fixed factor only over a range of sizes of order $Gm$. The two thresholds have not been compared, because $\theta_1$ is not computed.

## Three notions to keep apart

| Notion | Meaning | What PR173 says |
|---|---|---|
| Non-summable | $\sum_k\gamma_{\nu2^k}=\infty$ on one, hence every, orbit in $\mathcal N$ | Every test fails at every size, for all ranks and all $H$. For each fixed $H$, $q_m(m)>H$ or $q_m(m)-\lambda_m^{-4m}Z_1(2m,2m)>\delta_H$ at every $m$. By FR5 for one point, $\limsup\kappa_n^{1/n}\ge1$. |
| Strict floor | $\kappa_n\ge c>0$ at every size | **Not implied by non-summability here.** The second alternative above bounds a difference of unit traces and not $\kappa_m$. A non-summable rule with $\kappa_n\to0$ is not excluded. If the heat is bounded at all sizes of an orbit, a non-summable orbit has a floor there, by the dichotomy [PR156 CF3](../casimir-floor/proof.md#5-cf3-the-floor). PR162 HF9 gives a floor in a family under the hypotheses above. |
| Physical fixed point | A nontrivial scale-invariant limit with a simple joint vacuum, charges, marked operations and locality | **Nothing.** Neither non-summability nor a floor gives any of these. The [joint test of PR151](../vacuum-return/limits.md#2-the-joint-test) and the [marked operations](../../../PLAN.md#what-a-readout-needs) are separate. |

**Failure of a test.** Failure at finitely many sizes proves nothing. Failure at every size with fixed parameters does not prove non-summability either. A summable rule may have $v_1\ge H$ in FR3 and FR3a, or some $v_p>R_p$ in the test of FR2.

**Several vacua.** A summable rule may have $v_1\ge2$. The one-orbit criterion [PR151 VR3](../vacuum-return/doubling.md#1-the-inequality) concerns $v_1=1$ and is explicit there. FR2 allows any rank bounds, but needs the progression.

## What stays open

- No compact family of **literal** self-turned faces, $S(F)=F$, is shown to have a non-summable member. [FR5 3(a)](families.md#3-compact-families-and-coexistence) needs two summable members with different vectors **and** $v_1=1$ at every summable member, and neither is supplied.
- Whether a non-summable rule from a **literal** self-turned face must have bounded heat. For general data (F) the answer is no. The face of [PR158 T](../charged-fold/square.md#2-sharpness-when-a-fixed-involution-implements-the-turn), whose turn is a conjugation, has $\kappa_n=2n\log d_u$ with $d_u>1$ and unbounded $\varepsilon_n$, for every nontrivial category.
- Whether a non-summable rule must have a positive floor when no heat bound is assumed.
- Whether a literal self-turned face on the given category can be shown to satisfy the strict joint-vacuum test of [PR151 VR5](../vacuum-return/limits.md#2-the-joint-test) with bounded heat.
- Whether an explicit threshold or an exponential rate holds on one doubling orbit for **general** summable data, several unit vacua included. For $v_1=1$ PR151 VR3 has both.
- Whether two rules can be joined through coexistence by strictly positive faces. Lemma R2 always produces a kernel.

## Dependencies

| Input | Used in |
|---|---|
| [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace) through [PR151 VR0(i)–(iii)](../vacuum-return/closed.md#1-families-of-transfers) | FR1–FR5 |
| [PR158 S ⟨1⟩1–2](../charged-fold/square.md#1-square-test) | FR1–FR5. In FR1 it puts the entries of the lists in $[0,1]$ |
| [PR162 HF0](../heat-windows/proof.md#2-hf0-convexity-and-the-bulk-limit) | FR2–FR5, where (0) of the first part also gives it |
| [PR162 HF4(i), (iii)](../heat-windows/proof.md#6-hf4-summable-and-non-summable-orbits), which uses PR156 | FR4 ⟨1⟩1 |
| [PR151 VR3, VR3.1(iii)](../vacuum-return/doubling.md) | FR5 3(a) |
| [VR0(iv)](../vacuum-return/closed.md#1-families-of-transfers), [A1](../../annulus-lattice.md#2-results), [A24 §1](../../turned-strip.md#1-the-cut), the method of [PR140 §3](../gap-heat/README.md#3-doubling-the-strand) | Lemma R2, FR5 3(b) |

No literature search was made and no novelty is claimed. No numerics were used.
