# PR168 final referee confirmation

I verified the archived v2 files against both [algebra-recheck-sol.md](algebra-recheck-sol.md) and [circles-recheck-sol.md](circles-recheck-sol.md). Both reports sign the same three SHA-256 digests, and all three archived files match them. I checked the complete v2-to-final diffs and read the final guide against the outputs.

## Changes since the two rechecks

| File | Final lines changed | Assessment |
|---|---|---|
| [algebra.md](../../../reconstruction/charged-zero-spaces/algebra.md#5-one-tolerance-for-all-transfers) | 370 | The prose now qualifies attainment of $a'_{\mathcal C}$ by finiteness. The definition, hypotheses, numbered outputs and proof are unchanged. |
| [circles.md](../../../reconstruction/charged-zero-spaces/circles.md#5-a-uniform-form-and-the-test-with-a-larger-threshold) | 324 | The closing paragraph now gives the joint limsup in $[2,a^{\rm et}_{\mathcal C})$ under (H), with the unit limsup at the same $K$ strictly below $2$. This matches (15). The numbered statements, hypotheses and arguments are unchanged. |
| [README.md](../../../reconstruction/charged-zero-spaces/README.md) | 24–28, 38, 40, 42–43, 51, 76 | The hypothesis table, output summaries, several-unit-grounds qualification and comparison to PR167 were clarified. No mathematical output changed. Remaining guide wording is identified below. |

| Finding | Final status | Verification |
|---|---|---|
| A7a | Resolved | The minimum is attained when finite. |
| A8a | Resolved | The PR168.3 row now uses exactly the maximum over nonunit labels, the strict limsup and a common integer $K\ge1$. |
| A8b | Resolved | The guide adds commuting projections in (Z), the generating symmetrically self-dual strand in (R), separates PR168.9 from the distinct PR168.10 tests, and limits the several-unit-grounds sentence to the limiting algebra. |
| A8c | Resolved as requested | The guide specifies the normalised power in PR168.5, the uniform overlap in PR168.7 and the arcs on the $\ell$-cell ring in PR168.8. The scope refinements below concern additional quantifiers in those summaries. |
| A8d | Resolved | The guide separates the abstract estimate from its half-ring application and keeps $0<g\le n$. The PR167.3 comparison is qualified by small $\epsilon$. |
| C5 | Resolved | The (R) row states symmetric self-duality, the unit and generation. The (H) row specifies nonvanishing at an even size of at least four. |
| C6 | Resolved | The guide uses the phase-normalised half-rotation condition for PR167.4 and the ratio threshold $1/a_{\mathcal C}$ with (Heat) and simple unit grounds in every closed limit for PR167.5(ii). |
| C7 | Resolved | The closing paragraph in circles.md states the joint interval and the separate unit limsup at the same aspect. |

## Remaining guide wording

| Severity | Line | Exact replacement or addition |
|---|---|---|
| MINOR | 9 | Replace “agrees with a simple unit vacuum on every neutral word of half the ring, with an explicit constant” with “has expectations on every neutral half-ring word that differ from those of the simple unit vacuum by the bound in PR168.2(iii)”. |
| MINOR | 35 | Replace “The bend of a rectangular map on one strand, and translates of words on every ring” with “Rectangular covariance of the bend and cyclic translates of proper words on rings with $N\ge2$ strands”. |
| MINOR | 41 | Replace “are covariant under rotation. The best endpoint” with “are covariant under the change of cut in (i). The best contractive endpoint”. |
| MODERATE | 42 | Add “with $\delta n_i\ge1$ at late sizes” and replace “with $\theta_p=1$” with “with $\theta_p=1$ whenever $N_p>0$”. The output constrains the twists of the charges present in the algebra. |
| MINOR | 43 | Insert “for $\ell\in\mathcal O$, $\ell\ge2\nu$, even $\ell<n\le3\ell/2$, a power of two $K\ge1$ and $e\ge0$” after “Under (H)”. |
| MINOR | 45 | Specify “for fixed $K$ a power of two” in (i) and “for one $K=2^j$ with $j\ge1$” in (ii). The “late size” in (i) refers to $\ell\in\mathcal O$ with $\ell\ge\max(2\nu,\ell_*)$. |
| MINOR | 74 | Replace the last sentence with “For the same $K$, a joint limsup in $[2,a^{\rm et}_{\mathcal C})$ suffices under (H) if the unit limsup is strictly below $2$.” This matches the repaired closing paragraph of circles.md. |

These are guide changes. No change to a theorem statement or proof is needed. The guide keeps (P), (Z), heat on an orbit, a simple limiting unit ground and the joint gap separate. Its comparison with PR167 correctly distinguishes the mirror average, the individual-half estimates and the two algebra thresholds.

## Final verdicts

| Output | Verdict on the final files |
|---|---|
| (P5) and compression | **Accepted**, with the stated scalar multiplicity-space inner product and nonzero compression condition. |
| PR168.0 | **Accepted**, rectangular covariance and word translations on the stated ranges. |
| PR168.1 | **Accepted**, for nonzero transfers of (R) at even $n\ge2$. |
| PR168.2 | **Accepted**, including the constants and the rotated-half estimate for (R). |
| PR168.3 | **Accepted**, with the unit gap in the pair-test direction and the test over nonunit charges. |
| PR168.4 | **Accepted** under (Z), with $N_1=1$ for (ii) and (iii) and R2 on every charged input. |
| PR168.5 | **Accepted**, with the stated rank, heat-sum flatness and strict threshold conditions in their respective clauses. |
| PR168.6 | **Accepted** on the geometric recheck, including R1 on every charged input. |
| PR168.7 | **Accepted** on the geometric recheck, with (R), (Z), $N_1=1$ and the uniform overlap hypotheses. |
| PR168.8 | **Accepted** on the geometric recheck, including the exponent $5KM_0\eta+2Ke$ and the strict $\Gamma(e)<2$ hypothesis in (ii). |
| PR168.9 | **Accepted** on the geometric recheck, separately for each closed limit and scale under (H) with a simple unit ground. |
| PR168.10 | **Accepted** on the geometric recheck, with the hypotheses of each clause and both strict limsups at one aspect in (ii). |

The two recheck verdicts carry over. The geometric referee's R1 signature and check of $5KM_0\eta+2Ke$ carry over because the complete PR168.6–PR168.9 arguments are identical. I confirm my R2 signature for the final files. Formula (4), the consistent-corner identification and the proof of $L_\xi\Pi=\Pi L_\xi$ for every input are identical.

Existence of a passing transfer, exclusion of a nontrivial zero algebra without a further strict test, and the structure for $N_1\ge2$ under (H) remain open. So do the half-ring overlap requirement in PR168.7, access from arcs of a fixed fraction well below one half, and explicit uniform tolerances in PR168.5 and PR168.10. These are results on supplied transfers. PR0 remains open.

*Signed 23 December 2026 · gpt-6.2-sol · SHA-256 README.md 8ee065710020ab09389fa1f6b0cb5a128b201b4fb35c579d0c734e55ecd0c89c · algebra.md 4a5aa7f593b499f48b82abb77a00332242c9402230fc9ee6d8f413a9a5f445cf · circles.md 44c5550714c7ea62f2088b53efaae6af1d0e81f8694f2425109d5df7afaac36e*
